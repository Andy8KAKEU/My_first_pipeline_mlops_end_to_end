from kedro.runner import SequentialRunner
from nyc_pipeline_mlops_2026.pipelines.processing.pipeline import create_pipeline

def test_pipeline(catalog_test):
    runner = SequentialRunner(catalog_test)
    pipeline = create_pipeline()
    assert pipeline is not None
    pipeline_output = runner.run(pipeline, catalog_test)
    assert pipeline_output is not None
    assert pipeline_output["X_train"].load().shape[0] == pipeline_output["y_train"].load().shape[0] 
    assert pipeline_output["X_test"].load().shape[0] == pipeline_output["y_test"].load().shape[0]
    