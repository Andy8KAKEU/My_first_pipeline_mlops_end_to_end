from nyc_pipeline_mlops_2026.pipelines.processing.nodes import clean_data, transform_data, split_data


def test_clean_data(dataset_NaN):
    df = clean_data(dataset_NaN)
    assert df.shape[0] == 0
    assert df.shape[1] == 20
    assert df.isnull().sum().sum() == 0
    assert df.duplicated().sum() == 0


def test_transform_data(dataset_NaN):
    result = transform_data(dataset_NaN)
    df = result["data"]
    assert "pickup_hour" in df.columns
    assert "pickup_dayofweek" in df.columns
    assert "pickup_day" in df.columns
    assert "is_weekend" in df.columns

    assert "dropoff_hour" in df.columns
    assert "dropoff_dayofweek" in df.columns
    assert "dropoff_day" in df.columns
    assert "is_weekend" in df.columns

    assert "trip_duration_min" in df.columns
    
    assert "avg_speed_mph" in df.columns
 
    assert "tpep_pickup_datetime" not in df.columns
    assert "tpep_dropoff_datetime" not in df.columns


def test_encoder(dataset_NaN):
    df = transform_data(dataset_NaN)
  #  assert df["store_and_fwd_flag"] in ["int64", "int32"]
  #  assert df["PULocationID"] in ["int64", "int32"]
  #  assert df["DOLocationID"] in ["int64", "int32"]


def test_split_data(data_split, test_ratio, random_state):
    result = split_data(data_split, test_ratio, random_state)
    X_train = result["X_train"]
    X_test = result['X_test']
    y_train = result['y_train']
    y_test = result["y_test"]

    assert X_train.shape[0] == 6
    assert X_test.shape[0] == 3
    assert y_train.shape[0] == 6
    assert y_test.shape[0] == 3
    