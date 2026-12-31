"""
    Time -> Counter - time - map
"""

from collections import Counter

# counter1 = Counter({'apple': 3, 'banana': 2})
# counter2 = Counter({'apple': 2, 'orange': 4})
# counter1.update(counter2)
# print(counter1)

# ----

import time

# print('Hello')
# time.sleep(2)
# print("Python")
# time.sleep(3)
# print("Pyforge!")

# ----

# start = time.time()
# time.sleep(3)
# end = time.time()
# print("Execution Time: ", end - start)

# ----

# current_time = time.ctime()
# print("Today's Date & Time: ", current_time)

# ----

import os

folder = "Pyforge"
filename = 'students.json'

file_path = os.path.join(folder, filename)
print(file_path)



