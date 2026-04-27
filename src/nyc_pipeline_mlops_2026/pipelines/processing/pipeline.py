"""
This is a boilerplate pipeline 'processing'
generated using Kedro 1.3.0
"""

from kedro.pipeline import Node, Pipeline
from .nodes import clean_data, transform_data, split_data


def create_pipeline(**kwargs) -> Pipeline:
    return Pipeline(
        [
            Node(clean_data, "primary", "dataset"),
            Node(
                transform_data,
                "dataset",
                dict(
                    transformed_dataset="transformed_dataset", transform_pipeline="transform_pipeline"
                ),
            ),
            Node(
                split_data,
                ["transformed_dataset", "params:test_ratio", "params:random_state"],
                dict(
                    X_train="X_train",
                    X_test="X_test",
                    y_train="y_train",
                    y_test="y_test",
                ),
            ),
        ]
    )
