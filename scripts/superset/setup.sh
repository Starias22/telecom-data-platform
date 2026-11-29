export SUPERSET_CONFIG_PATH="$(pwd)/superset/config.py"

export FLASK_APP=superset

superset db upgrade

superset fab create-admin

superset init

superset run -p 8088 --with-threads --reload

# http://localhost:8088
