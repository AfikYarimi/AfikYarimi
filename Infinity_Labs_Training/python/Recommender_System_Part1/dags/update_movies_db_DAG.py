from datetime import datetime
from airflow import DAG
from airflow.providers.standard.operators.python import PythonOperator
from dags import Load_MovieLens_100K_Dataset_MySQL as load_ml


def update_movielens_db():
    load_ml.load_dataset_table_to_mysql()

with DAG(
    dag_id="update_ml_db_6pm_dag",
    start_date=datetime(2025, 11, 23, 18, 0, 0),
    schedule="0 18 * * *",
    catchup=False
) as dag:

    update_task = PythonOperator(
        task_id="update_movielens_db",
        python_callable=update_movielens_db
    )
