
from datetime import timedelta

from airflow import DAG

from dags.utils.pipeline_factory import build_pipeline, DEFAULT_ARGS
from config.config import DAGS_TAG

with DAG(
        dag_id="incremental_pipeline",
        description="""
        Run the daily incremental data pipeline to extract, stage, validate, and load new data into the data warehouse.
        Populate customer lifecycle events, and refresh the analytical materialized views.
        """,
        tags=[DAGS_TAG],
        default_args=DEFAULT_ARGS

) as dag:
        build_pipeline(dag,
                       incremental=True
                       )