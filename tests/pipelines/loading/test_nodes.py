import pandas as pd
from nyc_pipeline_mlops_2026.pipelines.loading.nodes import load_data


def test_load_data(gcs_primary_folder):
    df = load_data(gcs_primary_folder)
    assert isinstance(df, pd.DataFrame)
    assert not df.empty
    assert "fare_amount" in df.columns
    assert "VendorID" in df.columns
    assert "tpep_pickup_datetime" in df.columns
    assert "tpep_dropoff_datetime" in df.columns
    assert "passenger_count" in df.columns
    assert "trip_distance" in df.columns
    assert "RatecodeID" in df.columns
    assert "store_and_fwd_flag" in df.columns
    assert "PULocationID" in df.columns
    assert "DOLocationID" in df.columns
    assert "payment_type" in df.columns
    assert "extra" in df.columns
    assert "mta_tax" in df.columns
    assert "tip_amount" in df.columns
    assert "tolls_amount" in df.columns
    assert "improvement_surcharge" in df.columns
    assert "total_amount" in df.columns
    assert "congestion_surcharge" in df.columns
    assert "Airport_fee" in df.columns
    assert "cbd_congestion_fee" in df.columns

    # check types
    assert df["fare_amount"].dtype == "float64"
    assert df["VendorID"].dtype == "int32"
    assert df["tpep_pickup_datetime"].dtype == "datetime64[us]"
    assert df["tpep_dropoff_datetime"].dtype == "datetime64[us]"
    assert df["passenger_count"].dtype == "float64"
    assert df["trip_distance"].dtype == "float64"
    assert df["RatecodeID"].dtype == "float64"
    assert df["store_and_fwd_flag"].dtype == "string"
    assert df["PULocationID"].dtype == "int32"
    assert df["DOLocationID"].dtype == "int32"
    assert df["payment_type"].dtype == "int64"
    assert df["extra"].dtype == "float64"
    assert df["mta_tax"].dtype == "float64"
    assert df["tip_amount"].dtype == "float64"
    assert df["tolls_amount"].dtype == "float64"
    assert df["improvement_surcharge"].dtype == "float64"
    assert df["total_amount"].dtype == "float64"
    assert df["congestion_surcharge"].dtype == "float64"
    assert df["Airport_fee"].dtype == "float64"
    assert df["cbd_congestion_fee"].dtype == "float64"
