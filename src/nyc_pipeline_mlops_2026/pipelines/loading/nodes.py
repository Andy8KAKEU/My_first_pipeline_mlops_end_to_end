"""
This is a boilerplate pipeline 'loading'
generated using Kedro 1.3.0
"""
from google.cloud import storage
import pandas as pd

def load_data(project: str, bucket_path: str):
    storage_client = storage.Client()
    bucket_name = bucket_path.split("/")[0]
    folder = "/".join(bucket_path.split("/")[1:])
    blob = storage_client.bucket(bucket_name).blob(folder)
    blob.download_to_filename("/tmp/primary.parquet")
    df = pd.read_parquet("/tmp/primary.parquet")
    print("Données chargées avec succès")
    return df
    