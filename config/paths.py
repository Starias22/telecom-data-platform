from pathlib import Path

PROJECT_ROOT = "/home/starias/myprojects/telecom-data-platform"

DATA_DIR = Path(PROJECT_ROOT) / "data"
RAW_DATA_DIR = Path(DATA_DIR) / "raw"

OFFERS_OUTPUT_FILE_NAME = "offers.csv"
OFFER_BILLINGS_OUTPUT_FILE_NAME = "offer_billings.csv"
OFFER_CONFIGS_OUTPUT_FILE_NAME = "offer_configs.csv"

CURSTOMERS_OUTPUT_FILE_NAME = "customers.csv"
SUBSCRIPTIONS_OUTPUT_FILE_NAME = "subscriptions.csv"
PURCHASES_OUTPUT_FILE_NAME = "purchases.csv"
SERVICES_USAGE_OUTPUT_FILE_NAME = "services_usage.csv"

PURCHASES_DIR = DATA_DIR / "purchases"

SQL_DIR = Path(PROJECT_ROOT) / "sql/"
SQL_INITIAL_SETUP_MAIN_FILE_PATH = SQL_DIR / "initial_setup/main.sql"
SQL_QUALITY_CHECKS_FILE_PATH = SQL_DIR / "quality_checks/check_data_quality.sql"

SQL_LOAD_DIR = SQL_DIR / "load"
INITIAL_LOAD_SQL_FILE_PATH = SQL_LOAD_DIR / "initial_load.sql"
INCREMENTAL_LOAD_SQL_FILE_PATH = SQL_LOAD_DIR / "incremental_load.sql"

ENV_FILE_PATH = Path(PROJECT_ROOT) / ".env"

SQL_ANALYTICS_DIR = SQL_DIR / "analytics"
MONTHLY_CUSTOMER_ACTIVITY_SQL_FILE_PATH = SQL_ANALYTICS_DIR / "monthly_customer_activity.sql"
DAILY_CUSTOMER_LIFECYCLE_EVENTS_SQL_FILE_PATH = SQL_ANALYTICS_DIR / "daily_customer_lifecycle_events.sql"
CUSTOMER_RETENTION_SQL_FILE_PATH = SQL_ANALYTICS_DIR / "monthly_customer_retention.sql"


MT_VIEWS_REFRESH_SQL_FILE_PATH = SQL_ANALYTICS_DIR / "refresh_mt_views.sql"

SUPERSET_DIR = Path(PROJECT_ROOT) / "superset"
SUPERSET_EXPORT_DIR = SUPERSET_DIR / "exports"
SUPERSET_ENV_FILE_PATH = SUPERSET_DIR / ".env"





