import re
from datetime import date, timedelta
from dateutil.relativedelta import relativedelta

fmt_datetime = lambda  dt:dt.replace("-", "").replace(":", "").replace(" ", "")

def get_num_records(psql_copy_cmd_output=str):
      numbers = re.findall(r'COPY (\d+)', psql_copy_cmd_output)
      return [int(n) for n in numbers]

previous_month = lambda:date.today().replace(day=1) - relativedelta(months=1)

yesterday = lambda: date.today().replace(day=1) - timedelta(days=1)

if __name__ == "__main__":
      # num_records = get_num_records("COPY 100 COPY 10000")
      # print(num_records)    
    x = previous_month()
    print(x)

    y = yesterday()
    z = lambda : print(y)

    print(z())