"""
    Modules
"""

# import math
# number = 81
# print(math.sqrt(number))

# ----

# from math import sqrt

# number = 144
# print(sqrt(number))

# ----

# from math import sqrt, pow

# print(sqrt(64))
# print(pow(2, 3))

# ----

# import math as m
# print(m.sqrt(121))

# ----

# import random

# number = random.randint(1, 100)
# print(number)

# ----

# import random

# colors = ['red', 'blue', 'green']
# print(random.choice(colors))

# ----

# import random

# languages = ["Python", "Javascript", 'Java']
# language = random.choice(languages)
# print(language)

# ----

# import datetime

# today = datetime.date.today()
# print(today)

# ----

# import datetime

# now = datetime.datetime.now()
# print(now)

# ----

# import os

# current_path = os.getcwd()
# print(current_path)

# ----

# import os

# print(os.path.exists("modules.py"))

# ----

# import os
# os.makedirs('test_folder')
# print(os.path.exists('test_folder'))

# ----

# import os
# print(os.listdir())

# ----

# import os
# print(os.getcwd())
# os.chdir('test_folder/')
# print(os.getcwd())

# ----

# import os

# folder = 'test_folder'
# filename = 'data.txt'

# result = os.path.join(folder, filename)
# print(result)

# ----

# import shutil

# shutil.copy('test_folder/source2.txt', 'test_folder/source.txt')
# print('File Copied!')

# ----

# import sys

# print(f"Python Version: {sys.version}")
# print(f"Python Path: {sys.executable}")
# print(f"Arguments: {sys.argv}")

# ----

# import math

# print(math.sqrt(144))
# print(math.factorial(5))
# print(math.pi)

# ----
# import random

# language = ['Python', 'Java', 'C++', 'Javascript']
# print(random.choice(language))
# print(random.randint(1, 100))
# x = [random.randint(1, 100) for i in range(3)]
# print(x)

# ----

# import datetime

# now = datetime.datetime.now()

# print(now.year)
# print(now.strftime("%B"))

# ----

# from collections import Counter

# text = 'python programming'
# result = Counter(text)
# print(result)
# print(result.most_common(1))

# ----

import shutil

shutil.copy('test_folder/source.txt', 'test_folder/source2.txt')

print("File Copied Successfully!")



