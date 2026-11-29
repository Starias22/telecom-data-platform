import re
from datetime import date
fmt_datetime = lambda  dt:dt.replace("-", "").replace(":", "").replace(" ", "")

def get_num_records(psql_copy_cmd_output=str):
      numbers = re.findall(r'COPY (\d+)', psql_copy_cmd_output)
      return [int(n) for n in numbers]

def get_last_month_to_analyze():
    today = date.today()
    previous_month_num = today.month -1
    last_month_to_analyze = today.replace(month=previous_month_num, day=1)
    return last_month_to_analyze
if __name__ == "__main__":
      num_records = get_num_records("COPY 100 COPY 10000")
      print(num_records)
     