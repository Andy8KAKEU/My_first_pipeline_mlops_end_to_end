"""
This is a boilerplate pipeline 'loading'
generated using Kedro 1.3.0
"""

from kedro.pipeline import Node, Pipeline  # noqa
from .nodes import load_data

def create_pipeline(**kwargs) -> Pipeline:
    return Pipeline([
        Node(
            func=load_data,
            inputs=["params:gcp_project_id", "params:gcs_primary_folder"],
            outputs="primary",
        )
    ])
