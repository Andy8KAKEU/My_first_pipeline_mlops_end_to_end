"""
This is a boilerplate pipeline 'loading'
generated using Kedro 1.3.0
"""

from google.cloud import storage
import pandas as pd


def load_data(gcs_primary_folder: str):
    storage_client = storage.Client()
    bucket_name = gcs_primary_folder.split("/")[0]
    folder = "/".join(gcs_primary_folder.split("/")[1:])
    blob = storage_client.bucket(bucket_name).blob(folder)
    blob.download_to_filename("/tmp/primary.parquet")
    df = pd.read_parquet("/tmp/primary.parquet")
    df.to_csv("/tmp/primary.csv", index=False)
    print("Données chargées avec succès")
    return df
