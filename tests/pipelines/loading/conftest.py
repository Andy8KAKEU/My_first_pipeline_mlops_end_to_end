from kedro.io import MemoryDataset
from kedro.io import DataCatalog
import pytest


@pytest.fixture(scope="module")
def gcs_project_id():
    return "mlops-2026-474814"


@pytest.fixture(scope="module")
def gcs_primary_folder():
    return "nyc-2026/test/yellow_tripdata_test.parquet"


@pytest.fixture(scope="module")
def catalog_test(gcs_project_id, gcs_primary_folder):
    catalog = DataCatalog(
        {
            "params:project": MemoryDataset(gcs_project_id),
            "params:gcs_primary_folder": MemoryDataset(gcs_primary_folder),
        }
    )
    return catalog
