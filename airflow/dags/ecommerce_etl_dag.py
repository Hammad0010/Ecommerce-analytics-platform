from datetime import datetime, timedelta
import os
import sys

from airflow import DAG
from airflow.operators.python import PythonOperator

PROJECT_ROOT = "/opt/airflow/project"
SCRIPTS_PATH = os.path.join(PROJECT_ROOT, "scripts")
sys.path.append(SCRIPTS_PATH)

from main import run_pipeline


default_args = {
    "owner": "hammad",
    "depends_on_past": False,
    "email_on_failure": False,
    "email_on_retry": False,
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
}


def run_etl():
    os.environ["DB_USER"] = "postgres"
    os.environ["DB_PASSWORD"] = "test123"
    os.environ["DB_HOST"] = "host.docker.internal"
    os.environ["DB_PORT"] = "5432"
    os.environ["DB_NAME"] = "ecommerce_analytics"

    run_pipeline()


with DAG(
    dag_id="ecommerce_etl_pipeline",
    default_args=default_args,
    description="End-to-end ETL pipeline for ecommerce analytics platform",
    start_date=datetime(2026, 4, 1),
    schedule="0 2 * * *",
    catchup=False,
    tags=["etl", "postgres", "ecommerce"],
) as dag:

    run_pipeline_task = PythonOperator(
        task_id="run_ecommerce_etl",
        python_callable=run_etl,
    )

    run_pipeline_task