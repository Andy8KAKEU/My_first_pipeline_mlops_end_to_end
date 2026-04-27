"""
This is a boilerplate pipeline 'training'
generated using Kedro 1.3.0
"""

import numpy as np
import pandas as pd

from collections.abc import Callable

from sklearn.base import BaseEstimator, clone
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import RepeatedKFold

from lightgbm.sklearn import LGBMRegressor

from typing import Any, TypedDict
from hyperopt import hp, tpe, fmin

import warnings

warnings.filterwarnings("ignore")


class ModelSpec(TypedDict, total=True):
    name: str
    model_class: Callable[..., Any]  # Covers LGBMClassifier()
    params: dict[str, Any]  # Accepts hp.uniform etc.
    override_schemas: dict[str, type]


MODEL_SPECS: list[ModelSpec] = [
    {
        "name": "LightGBM",
        "model_class": LGBMRegressor,
        "max_evals": 20,
        "params": {
            "learning_rate": hp.uniform("learning_rate", 0.001, 1),
            "num_iterations": hp.quniform("num_iterations", 100, 1000, 20),
            "max_depth": hp.quniform("max_depth", 4, 12, 6),
            "num_leaves": hp.quniform("num_leaves", 8, 128, 10),
            "colsample_bytree": hp.uniform("colsample_bytree", 0.3, 1),
            "subsample": hp.uniform("subsample", 0.5, 1),
            "min_child_samples": hp.quniform("min_child_samples", 1, 20, 10),
            "reg_alpha": hp.choice("reg_alpha", [0, 1e-1, 1, 2, 5, 10]),
            "reg_lambda": hp.choice("reg_lambda", [0, 1e-1, 1, 2, 5, 10]),
        },
        "override_schemas": {
            "num_leaves": int,
            "min_child_samples": int,
            "max_depth": int,
            "num_iterations": int,
        },
    }
]


def get_model_config(instance: BaseEstimator) -> ModelSpec:
    """return the config dictionnary for a given model name"""
    for model_spec in MODEL_SPECS:
        model_cls: type = model_spec["model_class"]  # type: ignore (or guard below)
        if isinstance(instance, model_cls):
            return model_spec
    raise ValueError(f"Unsupported model type: {type(instance)}")


def train_model(
    instance: BaseEstimator,
    training_set: tuple[np.ndarray, np.ndarray],
    params: dict[str, Any] | None = None,
) -> BaseEstimator:
    model_conf = get_model_config(instance)
    params = params or {}

    override_schemas = model_conf.get("override_schemas", {})
    for p in params:
        if p in override_schemas:
            params[p] = override_schemas[p](params[p])

    model = clone(instance)
    model.set_params(**params)
    model.fit(*training_set)
    return model


def optimize_hyperparameters(
    instance: BaseEstimator,
    dataset: tuple[pd.DataFrame, pd.Series],
    search_space: dict,
    metric: Callable[[Any, Any], float],
    max_evals: int = 40,
) -> dict:
    x, y = dataset

    def objective(params):
        rep_kfold = RepeatedKFold(n_splits=4, n_repeats=1)
        score_test = []
        for train_index, test_index in rep_kfold.split(x):
            x_train, x_test = x.iloc[train_index, :], x.iloc[test_index, :]
            y_train, y_test = (
                y.iloc[train_index].values.flatten(),
                y.iloc[test_index].values.flatten(),
            )
            # on entraine une instance du modèle avec les paramètres params
            model = train_model(instance, (x_train, y_train), params)
            # on calcule le score de l'instance entrainée
            score_test.append(metric(y_test, model.predict(x_test)))
        return np.mean(score_test)

    best = fmin(
        fn=objective,
        space=search_space,
        algo=tpe.suggest,
        max_evals=max_evals,
    )
    return best


def auto_ml(
    X_train: np.ndarray,
    y_train: np.ndarray,
    X_test: np.ndarray,
    y_test: np.ndarray,
    max_evals: int = 40,
) -> dict[str, BaseEstimator]:
    x = pd.concat([X_train, X_test])
    y = pd.concat([y_train, y_test])

    opt_models = []
    for model_spec in MODEL_SPECS:
        # on optimise les hyperparamètres du modèle
        best_params = optimize_hyperparameters(
            model_spec["model_class"](),
            (x, y),
            model_spec["params"],
            metric=lambda y_true, y_pred: mean_absolute_error(y_true, y_pred),
            max_evals=max_evals,
        )
        print("done")
        # on entraine le modèle avec les hyperparamètres optimisés
        model = train_model(
            model_spec["model_class"](),
            (X_train, y_train),
            best_params,
        )
        opt_models.append(
            {
                "model": model,
                "name": model_spec["name"],
                "params": best_params,
                "score": mean_absolute_error(y_test, model.predict(X_test)),
            }
        )

    best_model = max(opt_models, key=lambda x: x["score"])
    return dict(model=best_model)
