"""
This is a boilerplate pipeline 'processing'
generated using Kedro 1.3.0
"""

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder


def clean_data(data: pd.DataFrame) -> pd.DataFrame:
    print("Nettoyage des données : noeud 1")
    print("Nombre de lignes avant nettoyage: ", len(data))
    data = data[data["fare_amount"] > 0]
    data = data[data["total_amount"] > 0]
    data = data[data["total_amount"] <= 500]
    data = data[data["trip_distance"] > 0]
    data = data[data["trip_distance"] <= 200]
    data = data[data["passenger_count"] > 0]
    data = data[data["passenger_count"] < 10]
    data = data.dropna()
    print("Nombre de lignes après nettoyage: ", len(data))
    return data


def transform_data(
    data: pd.DataFrame,
) -> dict[str, pd.DataFrame | dict[str, LabelEncoder]]:
    print("Transformation des données : noeud 2")
    print("Nombre de lignes avant transformation: ", len(data))

    # drop unique columns
    data = data.drop(["VendorID"], axis=1)


    # Extraire des features temporelles depuis pickup_datetime
    data["pickup_hour"] = data["tpep_pickup_datetime"].dt.hour
    data["pickup_dayofweek"] = data["tpep_pickup_datetime"].dt.dayofweek
    data["pickup_day"] = data["tpep_pickup_datetime"].dt.day
    data["is_weekend"] = (data["pickup_dayofweek"] >= 5).astype(int)

    # Extraire les features temporelles depuis dropoff_datetime
    data["dropoff_hour"] = data["tpep_dropoff_datetime"].dt.hour
    data["dropoff_dayofweek"] = data["tpep_dropoff_datetime"].dt.dayofweek
    data["dropoff_day"] = data["tpep_dropoff_datetime"].dt.day
    data["is_weekend"] = (data["dropoff_dayofweek"] >= 5).astype(int)

    # Durée du trajet en minutes
    data["trip_duration_min"] = (
        data["tpep_dropoff_datetime"] - data["tpep_pickup_datetime"]
    ).dt.total_seconds() / 60

    # Filtrer durées aberrantes (< 1 min ou > 180 min)
    data = data[(data["trip_duration_min"] > 1) & (data["trip_duration_min"] <= 180)]

    # Vitesse moyenne (mph)
    data["avg_speed_mph"] = data["trip_distance"] / (data["trip_duration_min"] / 60)
    data = data[(data["avg_speed_mph"] > 0) & (data["avg_speed_mph"] <= 100)]

    # supprimer les colonnes inutiles
    data = data.drop(["tpep_pickup_datetime", "tpep_dropoff_datetime"], axis=1)

    # encodage
    encoders = []
    transform_pipeline: dict[str, LabelEncoder] = {}
    for label in ["store_and_fwd_flag", "PULocationID", "DOLocationID"]:
        data[label] = data[label].astype("string").fillna("unknown")
        encoder = LabelEncoder()
        data[label] = encoder.fit_transform(data[label])
        encoders.append((label, data[label]))
        transform_pipeline[label] = encoder

    print("Nombre de lignes après transformation: ", len(data))
    return dict(transformed_dataset=data, transform_pipeline=transform_pipeline)


def split_data(
    data: pd.DataFrame, test_ratio: float, random_state: int
) -> dict[str, pd.DataFrame]:
    print("Séparation des données : noeud 3")
    print("Nombre de lignes avant séparation: ", len(data))
    X = data.drop("total_amount", axis=1)
    y = data["total_amount"]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_ratio, random_state=random_state
    )
    print("Nombre de lignes après séparation: ", len(X_train))
    print("Nombre de lignes après séparation: ", len(X_test))
    return dict(X_train=X_train, X_test=X_test, y_train=y_train, y_test=y_test)
