from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
from capstone25.utils.config import load_config
from capstone25.components.data_ingestion import ingest_data

def ingestion_wrapper():
    config = load_config()
    ingest_data(config)

with DAG(
    dag_id='data_ingestion_dag',
    default_args={"owner": "airflow","start_date": datetime(2025,1,1)},
    schedule_interval=None,
    start_date=datetime(2025, 1, 1),
    catchup=False,
    tags=["ingestion"]
) as dag:
    download_task = PythonOperator(
        task_id='download_data',
        python_callable=ingestion_wrapper
    )

    download_task
