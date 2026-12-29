"""
    Python Standard Library
"""

import datetime
from datetime import timedelta


# today = datetime.date.today()
# print(today)
# print(today.year)
# print(today.month)
# print(today.day)

# ----

# import datetime
# birthday = datetime.date(2005, 8, 15)
# print(birthday)

# ----
# import datetime

# start = datetime.date(2020, 5, 10)
# end = datetime.date(2026, 12, 20)
# difference = end - start
# print(difference)

# ----

# import datetime

# now = datetime.datetime.now()
# print(now)
# print(now.hour)
# print(now.minute)
# print(now.second)

# ----

# today = datetime.date.today()
# formatted = today.strftime("%d/%m/%Y")
# print(formatted)

# ----

# date_string = "20/12/2026"
# converted = datetime.datetime.strptime(date_string, "%d/%m/%Y")
# print(converted)
# print(converted.year)

# ----

# from datetime import timedelta

# today = datetime.date.today()
# future = today + timedelta(days=10)
# print(future)

# ----

# today = datetime.date.today()
# past_date = today - timedelta(days=15)
# print(past_date)

# ----

# date1 = datetime.date(2025, 5, 10)
# date2 = datetime.date(2026, 8, 20)

# print(date1 > date2)
# print(date1 < date2)

# ----

# birthday = datetime.date(2005, 8, 15)
# today = datetime.date.today()

# age = today - birthday
# print(age.days)

# ----

# from datetime import datetime

# date_string = "2025-08-15"
# result = datetime.strptime(date_string, "%Y-%m-%d")
# print(result)
# print(result.year)
# print(result.month)
# print(result.day)
# print(result.strftime("%d/%m/%Y"))

# ----

# from datetime import date

# today = date.today()
# target_date = date(2027, 6, 1)
# remaining = target_date - today
# print(remaining.days)

# ----

# from datetime import date

# my_date = date(2025, 8, 15)
# print(my_date.strftime("%A"))
# print(my_date.strftime("%a"))

# ----

# from datetime import date

# birthday = date(2008, 3, 20)
# today = date.today()

# age = today.year - birthday.year

# if (today.month, today.day) < (birthday.month, birthday.day):
#     age -= 1

# print(age)

# ----
# from datetime import date

# date1 = date(2025, 8, 15)
# date2 = date(2026, 12, 20)

# if date1 > date2:
#     newest = date1
# elif date2 > date1:
#     newest = date2

# print(f"Newest {newest}")

# ----

# Time
import time

# current_time = time.time()
# print(current_time)

# ----

# print('Starting...')
# time.sleep(5)
# print("Finished!")

# ----

# now = time.time()
# readable_time = time.ctime(now)
# print(readable_time)

# ----

# current_time = time.localtime()
# print(current_time)
# print(current_time.tm_year)
# print(current_time.tm_mon)
# print(current_time.tm_mday)

# ----

# local_time = time.localtime()
# print(local_time)
# print(local_time.tm_hour)
# print(local_time.tm_min)
# print(local_time.tm_sec)

# ----

# utc_time = time.gmtime()
# print(utc_time)
# print(utc_time.tm_year)
# print(utc_time.tm_hour)

# ----

# now = time.localtime()

# formatted_time = time.strftime(
#     "Year: %Y | Month: %m | Day: %d",
#     now
# )
# print(formatted_time)

# ----

# date_string = '2025-08-15'
# parsed_time = time.strptime(date_string, '%Y-%m-%d')
# print(parsed_time)
# print(parsed_time.tm_year)

# ----

# print(3)
# time.sleep(2)
# print(2)
# time.sleep(2)
# print(1)
# print('Go!')

# ----

# start = time.time()
# time.sleep(3)
# end = time.time()
# print("Execution Time: ", end - start)

# ----

# import time

# now = time.time()
# print(time.ctime(now))

# ----

# current = time.localtime()
# print(current.tm_year)
# print(current.tm_mon)
# print(current.tm_mday)
# print(current.tm_hour)
# print(current.tm_min)

# ----

# now = time.localtime()
# formatted = time.strftime("%Y/%m/%d | %H:%M:%S", now)
# print(formatted)

# ----

# date_string = '2025-08-15'
# result = time.strptime(date_string, '%Y-%m-%d')
# print(result.tm_year)
# print(result.tm_mon)
# print(result.tm_mday)

# ----

# start = time.time()
# current = time.localtime()

# result = time.strftime("%Y-%m-%d", current)
# print("Date: ", result)
# time.sleep(2)

# end = time.time()
# print("Execution Time: ", end - start)

# ----

# current = time.time()
# result = time.ctime(current)
# print(result)

# ----

# date_string = "2026-12-22"
# result = time.strptime(date_string, '%Y-%m-%d')
# print(result)
# print(result.tm_year)
# print(result.tm_mon)
# print(result.tm_mday)

# ----

# start = time.perf_counter()
# time.sleep(3)
# end = time.perf_counter()
# duration = end - start
# print(f"Execution Time: {duration:.2f} Seconds")

# ----

# current = time.localtime()
# result = time.mktime(current)
# print(f"Timestamp: ", result)

# ----

# print(f"Timezone: {time.timezone}")
# print(f"Daylight Saving: {time.daylight}")
# print(f"Timezone Names: {time.tzname}")

# ----

# utc = time.gmtime()
# local = time.localtime()
# print("UTC", time.strftime("%Y-%m-%d | %H:%M%S", utc))
# print("Local", time.strftime("%Y-%m-%d | %H:%M%S", local))

# ----




