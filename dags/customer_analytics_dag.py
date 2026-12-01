from airflow import DAG
from airflow.providers.standard.operators.python import PythonOperator


from config.config import DAGS_TAG, PERIODIC_DAGS_START_DATE
from src.analytics.populate_tables.monthly_customer_activity import  analyze_customer_activity
from src.analytics.populate_tables.monthly_customer_retention import analyze_customer_retention
from config.config import DAG_ARGS


def run_customer_activity_analysis(**context):
       today =  context["logical_date"].date()
       previous_month_num = today.month -1
       analysis_month = today.replace(month=previous_month_num, day=1)
       
       analyze_customer_activity(analysis_month=analysis_month)

def run_customer_retention_analysis(**context):
    today =  context["logical_date"].date()
    previous_month_num = today.month -1
    analysis_month = today.replace(month=previous_month_num, day=1)
    analysis_month =  context["logical_date"].date().replace(day=1)

    analyze_customer_retention(analysis_month=analysis_month)

def check():
    return True
              
with DAG(
        dag_id="customer_analytics",
        description="""
        Run monthly customer analytics processing to populate the customer activity 
        and customer retention tables, supporting customer behaviour analysis and retention monitoring.
        """,
        tags=[DAGS_TAG],
        default_args=DAG_ARGS,
        catchup=False,
        max_active_runs=1,
        schedule="0 3 1 * *", # The first day of every month at 03:00 AM
        start_date=PERIODIC_DAGS_START_DATE


):
        
        customer_activity_task = PythonOperator(
                        task_id="populate_customer_activity_table",
                        python_callable=run_customer_activity_analysis,      
                )

        customer_retention_task = PythonOperator(
                                task_id="populate_customer_retention_table",
                                python_callable=run_customer_retention_analysis      
                        )

if __name__ == "__main__":
      pass