
from airflow import DAG

from dags.utils.pipeline_factory import build_pipeline
from config.config import DAGS_TAG, DAG_ARGS, PERIODIC_DAGS_START_DATE

with DAG(
        dag_id="incremental_pipeline",
        description="""
        Run the daily incremental data pipeline to extract, stage, validate, and load new data into the data warehouse.
        Populate customer lifecycle events, and refresh the analytical materialized views.
        """,
        tags=[DAGS_TAG],
        default_args=DAG_ARGS,
        catchup=False,
        max_active_runs=1,
        schedule="0 2 * * *", # Everyday at 02:00 AM
        start_date=PERIODIC_DAGS_START_DATE

) as dag:
        build_pipeline(dag,
                       incremental=True
                       )