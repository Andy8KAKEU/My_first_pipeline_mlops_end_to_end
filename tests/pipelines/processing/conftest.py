import pytest
import pandas as pd
import numpy as np
from kedro.io import DataCatalog, MemoryDataset
from nyc_pipeline_mlops_2026.pipelines.loading.nodes import  load_data

@pytest.fixture(scope="module")
def dataset_NaN():
    return pd.DataFrame([
    {
        "fare_amount": 0,
        "total_amount": 10,
        "trip_distance": 10,
        "passenger_count": 1,
        "VendorID": 2,
        "tpep_pickup_datetime": pd.to_datetime("2022-01-01 00:00:00"),
        "tpep_dropoff_datetime": pd.to_datetime("2022-01-01 00:00:00"),
        "RatecodeID": 1,
        "store_and_fwd_flag": "N",
        "PULocationID": 1,
        "DOLocationID": 1,
        "payment_type": 1,
        "extra": 0,
        "mta_tax": 0,
        "tip_amount": 0,
        "tolls_amount": 0,
        "improvement_surcharge": 0,
        "congestion_surcharge": 0,
        "Airport_fee": 0,
        "cbd_congestion_fee": 0
    },

    {
        "fare_amount": 10,
        "total_amount": 0,
        "trip_distance": 10,
        "passenger_count": 1,
        "VendorID": 2,
        "tpep_pickup_datetime": pd.to_datetime("2022-01-01 00:00:00"),
        "tpep_dropoff_datetime": pd.to_datetime("2022-01-01 00:00:00"),
        "RatecodeID": 1,
        "store_and_fwd_flag": "N",
        "PULocationID": 1,
        "DOLocationID": 1,
        "payment_type": 1,
        "extra": 0,
        "mta_tax": 0,
        "tip_amount": 0,
        "tolls_amount": 0,
        "improvement_surcharge": 0,
        "congestion_surcharge": 0,
        "Airport_fee": 0,
        "cbd_congestion_fee": 0
    },

    {
        "fare_amount": 10,
        "total_amount": 600,
        "trip_distance": 10,
        "passenger_count": 1,
        "VendorID": 2,
        "tpep_pickup_datetime": pd.to_datetime("2022-01-01 00:00:00"),
        "tpep_dropoff_datetime": pd.to_datetime("2022-01-01 00:00:00"),
        "RatecodeID": 1,
        "store_and_fwd_flag": "N",
        "PULocationID": 1,
        "DOLocationID": 1,
        "payment_type": 1,
        "extra": 0,
        "mta_tax": 0,
        "tip_amount": 0,
        "tolls_amount": 0,
        "improvement_surcharge": 0,
        "congestion_surcharge": 0,
        "Airport_fee": 0,
        "cbd_congestion_fee": 0
    },

    {
        "fare_amount": 10,
        "total_amount": 10,
        "trip_distance": 0,
        "passenger_count": 1,
        "VendorID": 2,
        "tpep_pickup_datetime": pd.to_datetime("2022-01-01 00:00:00"),
        "tpep_dropoff_datetime": pd.to_datetime("2022-01-01 00:00:00"),
        "RatecodeID": 1,
        "store_and_fwd_flag": "N",
        "PULocationID": 1,
        "DOLocationID": 1,
        "payment_type": 1,
        "extra": 0,
        "mta_tax": 0,
        "tip_amount": 0,
        "tolls_amount": 0,
        "improvement_surcharge": 0,
        "congestion_surcharge": 0,
        "Airport_fee": 0,
        "cbd_congestion_fee": 0
    },

    {
        "fare_amount": 10,
        "total_amount": 10,
        "trip_distance": 300,
        "passenger_count": 1,
        "VendorID": 2,
        "tpep_pickup_datetime": pd.to_datetime("2022-01-01 00:00:00"),
        "tpep_dropoff_datetime": pd.to_datetime("2022-01-01 00:00:00"),
        "RatecodeID": 1,
        "store_and_fwd_flag": "N",
        "PULocationID": 1,
        "DOLocationID": 1,
        "payment_type": 1,
        "extra": 0,
        "mta_tax": 0,
        "tip_amount": 0,
        "tolls_amount": 0,
        "improvement_surcharge": 0,
        "congestion_surcharge": 0,
        "Airport_fee": 0,
        "cbd_congestion_fee": 0
    },

    {
        "fare_amount": 10,
        "total_amount": 10,
        "trip_distance": 10,
        "passenger_count": 0,
        "VendorID": 2,
        "tpep_pickup_datetime": pd.to_datetime("2022-01-01 00:00:00"),
        "tpep_dropoff_datetime": pd.to_datetime("2022-01-01 00:00:00"),
        "RatecodeID": 1,
        "store_and_fwd_flag": "N",
        "PULocationID": 1,
        "DOLocationID": 1,
        "payment_type": 1,
        "extra": 0,
        "mta_tax": 0,
        "tip_amount": 0,
        "tolls_amount": 0,
        "improvement_surcharge": 0,
        "congestion_surcharge": 0,
        "Airport_fee": 0,
        "cbd_congestion_fee": 0
    },

    {
        "fare_amount": 10,
        "total_amount": 10,
        "trip_distance": 10,
        "passenger_count": 10,
        "VendorID": 2,
        "tpep_pickup_datetime": pd.to_datetime("2022-01-01 00:00:00"),
        "tpep_dropoff_datetime": pd.to_datetime("2022-01-01 00:00:00"),
        "RatecodeID": 1,
        "store_and_fwd_flag": "N",
        "PULocationID": 1,
        "DOLocationID": 1,
        "payment_type": 1,
        "extra": 0,
        "mta_tax": 0,
        "tip_amount": 0,
        "tolls_amount": 0,
        "improvement_surcharge": 0,
        "congestion_surcharge": 0,
        "Airport_fee": 0,
        "cbd_congestion_fee": 0
    },

    {
        "fare_amount": 10,
        "total_amount": 10,
        "trip_distance": 10,
        "passenger_count": np.nan,
        "VendorID": 2,
        "tpep_pickup_datetime": pd.to_datetime("2022-01-01 00:00:00"),
        "tpep_dropoff_datetime": pd.to_datetime("2022-01-01 00:00:00"),
        "RatecodeID": 1,
        "store_and_fwd_flag": "N",
        "PULocationID": 1,
        "DOLocationID": 1,
        "payment_type": 1,
        "extra": 0,
        "mta_tax": 0,
        "tip_amount": 0,
        "tolls_amount": 0,
        "improvement_surcharge": 0,
        "congestion_surcharge": 0,
        "Airport_fee": 0,
        "cbd_congestion_fee": 0
    },
])

@pytest.fixture(scope="module")
def data_split():
    return pd.DataFrame([
    {"fare_amount": 10, "total_amount": 10, "trip_distance": 10, "passenger_count": 1,
     "tpep_pickup_datetime": pd.to_datetime("2022-01-01 00:00:00"),
     "tpep_dropoff_datetime": pd.to_datetime("2022-01-01 00:00:00"),
     "RatecodeID": 1, "store_and_fwd_flag": "N", "PULocationID": 1, "DOLocationID": 1,
     "payment_type": 1, "extra": 0, "mta_tax": 0, "tip_amount": 0, "tolls_amount": 0,
     "improvement_surcharge": 0, "total_amount": 10, "congestion_surcharge": 0,
     "Airport_fee": 0, "cbd_congestion_fee": 0},

    {"fare_amount": 10, "total_amount": 10, "trip_distance": 10, "passenger_count": 1,
     "tpep_pickup_datetime": pd.to_datetime("2022-01-01 00:00:00"),
     "tpep_dropoff_datetime": pd.to_datetime("2022-01-01 00:00:00"),
     "RatecodeID": 1, "store_and_fwd_flag": "N", "PULocationID": 1, "DOLocationID": 1,
     "payment_type": 1, "extra": 0, "mta_tax": 0, "tip_amount": 0, "tolls_amount": 0,
     "improvement_surcharge": 0, "total_amount": 10, "congestion_surcharge": 0,
     "Airport_fee": 0, "cbd_congestion_fee": 0},

    {"fare_amount": 10, "total_amount": 10, "trip_distance": 10, "passenger_count": 1,
     "tpep_pickup_datetime": pd.to_datetime("2022-01-01 00:00:00"),
     "tpep_dropoff_datetime": pd.to_datetime("2022-01-01 00:00:00"),
     "RatecodeID": 1, "store_and_fwd_flag": "N", "PULocationID": 1, "DOLocationID": 1,
     "payment_type": 1, "extra": 0, "mta_tax": 0, "tip_amount": 0, "tolls_amount": 0,
     "improvement_surcharge": 0, "total_amount": 10, "congestion_surcharge": 0,
     "Airport_fee": 0, "cbd_congestion_fee": 0},

    {"fare_amount": 10, "total_amount": 10, "trip_distance": 10, "passenger_count": 1,
     "tpep_pickup_datetime": pd.to_datetime("2022-01-01 00:00:00"),
     "tpep_dropoff_datetime": pd.to_datetime("2022-01-01 00:00:00"),
     "RatecodeID": 1, "store_and_fwd_flag": "N", "PULocationID": 1, "DOLocationID": 1,
     "payment_type": 1, "extra": 0, "mta_tax": 0, "tip_amount": 0, "tolls_amount": 0,
     "improvement_surcharge": 0, "total_amount": 10, "congestion_surcharge": 0,
     "Airport_fee": 0, "cbd_congestion_fee": 0},

    {"fare_amount": 10, "total_amount": 10, "trip_distance": 10, "passenger_count": 1,
     "tpep_pickup_datetime": pd.to_datetime("2022-01-01 00:00:00"),
     "tpep_dropoff_datetime": pd.to_datetime("2022-01-01 00:00:00"),
     "RatecodeID": 1, "store_and_fwd_flag": "N", "PULocationID": 1, "DOLocationID": 1,
     "payment_type": 1, "extra": 0, "mta_tax": 0, "tip_amount": 0, "tolls_amount": 0,
     "improvement_surcharge": 0, "total_amount": 10, "congestion_surcharge": 0,
     "Airport_fee": 0, "cbd_congestion_fee": 0},

    {"fare_amount": 10, "total_amount": 10, "trip_distance": 10, "passenger_count": 1,
     "tpep_pickup_datetime": pd.to_datetime("2022-01-01 00:00:00"),
     "tpep_dropoff_datetime": pd.to_datetime("2022-01-01 00:00:00"),
     "RatecodeID": 1, "store_and_fwd_flag": "N", "PULocationID": 1, "DOLocationID": 1,
     "payment_type": 1, "extra": 0, "mta_tax": 0, "tip_amount": 0, "tolls_amount": 0,
     "improvement_surcharge": 0, "total_amount": 10, "congestion_surcharge": 0,
     "Airport_fee": 0, "cbd_congestion_fee": 0},

    {"fare_amount": 10, "total_amount": 10, "trip_distance": 10, "passenger_count": 1,
     "tpep_pickup_datetime": pd.to_datetime("2022-01-01 00:00:00"),
     "tpep_dropoff_datetime": pd.to_datetime("2022-01-01 00:00:00"),
     "RatecodeID": 1, "store_and_fwd_flag": "N", "PULocationID": 1, "DOLocationID": 1,
     "payment_type": 1, "extra": 0, "mta_tax": 0, "tip_amount": 0, "tolls_amount": 0,
     "improvement_surcharge": 0, "total_amount": 10, "congestion_surcharge": 0,
     "Airport_fee": 0, "cbd_congestion_fee": 0},

    {"fare_amount": 10, "total_amount": 10, "trip_distance": 10, "passenger_count": 1,
     "tpep_pickup_datetime": pd.to_datetime("2022-01-01 00:00:00"),
     "tpep_dropoff_datetime": pd.to_datetime("2022-01-01 00:00:00"),
     "RatecodeID": 1, "store_and_fwd_flag": "N", "PULocationID": 1, "DOLocationID": 1,
     "payment_type": 1, "extra": 0, "mta_tax": 0, "tip_amount": 0, "tolls_amount": 0,
     "improvement_surcharge": 0, "total_amount": 10, "congestion_surcharge": 0,
     "Airport_fee": 0, "cbd_congestion_fee": 0},

    {"fare_amount": 10, "total_amount": 10, "trip_distance": 10, "passenger_count": 1,
     "tpep_pickup_datetime": pd.to_datetime("2022-01-01 00:00:00"),
     "tpep_dropoff_datetime": pd.to_datetime("2022-01-01 00:00:00"),
     "RatecodeID": 1, "store_and_fwd_flag": "N", "PULocationID": 1, "DOLocationID": 1,
     "payment_type": 1, "extra": 0, "mta_tax": 0, "tip_amount": 0, "tolls_amount": 0,
     "improvement_surcharge": 0, "total_amount": 10, "congestion_surcharge": 0,
     "Airport_fee": 0, "cbd_congestion_fee": 0},
])


@pytest.fixture(scope="module")
def test_ratio():
    return 0.3



@pytest.fixture(scope="module")
def gcs_project_id():
    return "mlops-2026-474814"


@pytest.fixture(scope="module")
def gcs_primary_folder():
    return "nyc-2026/test/yellow_tripdata_test.csv"


@pytest.fixture(scope="module")
def random_state():
    return 42

@pytest.fixture(scope="module")
def data_pipeline(gcs_primary_folder):
    return load_data(gcs_primary_folder)


@pytest.fixture(scope="module")
def catalog_test(test_ratio, random_state, gcs_primary_folder, data_pipeline):
    catalog = DataCatalog(
        {
            "primary" : MemoryDataset(data_pipeline),
            "dataset" : MemoryDataset(data_pipeline),
            "transformed_dataset" : MemoryDataset(data_pipeline),
            "params:test_ratio" : MemoryDataset(test_ratio),
            "params:random_state" : MemoryDataset(random_state),
            "params:gcs_primary_folder": MemoryDataset(gcs_primary_folder),
        }
    ) 
    return catalog
    
