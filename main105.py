# import random

# number = random.randint(1, 10)
# print(number)

# list = ['1', '22', '333', '444']

# import random
# GROUPS = ["RPO1", "RPO2", "RPO3"]
# NAMES = ["Анна", "Иван", "Петр", "Мария", "Ольга", "Дмитрий"]
# MIN_AGE = 18
# MAX_AGE = 60
# MIN_SCORE = 1
# MAX_SCORE = 5

# random.seed(5)

# users = []

# for pop in range(10):
#     user = {
#         "name": random.choice(NAMES),
#         "age": random.randint(MIN_AGE, MAX_AGE),
#         "score": [random.randint(MIN_SCORE, MAX_SCORE) for _ in range(5)],
#         "group": random.choice(GROUPS)
#     }
#     users.append(user)

# print(users)

from datetime import datatime
from datatime import date
import time

data_now = datatime.now()
print(data_now)
start = datatime.now()
user_enter = input('Введите информацию: ')
finish = datatime.now()

data = finish - start
parint(delta)
