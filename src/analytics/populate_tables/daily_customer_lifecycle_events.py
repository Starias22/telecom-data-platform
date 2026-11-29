import os

from dotenv import load_dotenv
from datetime import timedelta

from src.utils.psql_client import PsqlClient
from config.config import DATA_PLATFORM_DB, USER, HOST
from config.paths import DAILY_CUSTOMER_LIFECYCLE_EVENTS_SQL_FILE_PATH, ENV_FILE_PATH
from datetime import date

from src.utils.logger import get_logger

logger = get_logger(__name__)

load_dotenv(ENV_FILE_PATH)

env = os.environ.copy()

def customer_lifecycle_events(activity_date):
    output = PsqlClient(
        user=USER,
        host=HOST,
        env=env,
        db=DATA_PLATFORM_DB,
        variable_assignment=[
            f"activity_date={activity_date}"
            ]
    ).execute(
        input=DAILY_CUSTOMER_LIFECYCLE_EVENTS_SQL_FILE_PATH,
        is_sql_file=True
    )
    logger.info(output)

def customer_lifecycle_events_backfill():
    current_date = date(year=2020, month=1, day=1)
  
    yesterday = date.today().replace(day=date.today().day -1)
   
    
    while current_date <= yesterday:
        
        
        activity_date = current_date.strftime("%Y-%m-%d")

        logger.info(f"Current date: {activity_date}")
        customer_lifecycle_events(activity_date=activity_date)
        current_date += timedelta(days=1)
    return

if __name__ == "__main__":
    # customer_lifecycle_events(activity_date="2025-05-01")

    customer_lifecycle_events_backfill()
    pass
    