# responses = [False, False, True]

# print(any(responses))

# from itertools import zip_longest

# names = ['Alice', 'Bob', 'Charlie']
# scores = [85, 90, 78, 12, 11, 10]
# res = list(zip_longest(names, scores))
# print(res)
# res_dct = dict(zip_longest(names, scores))
# print(res_dct)

# tasks = ['Meeting', 'Workout', 'Study']
# for index, task in enumerate(tasks, start=1):
#     print(f'{index}. {task}')

# numbers = [3, 7, 8, 11, 6, 9]

# res = any(number % 2 == 0 for number in numbers)
# print(res)

# items = ['apple', 'banana', 'cherry', '45']
# res = all(type(item) == str for item in items)
# print(res)
# from itertools import zip_longest

# names = ["John", "Jane", "Alice", "Bob"]
# ages = [23, 29, 22, 35]

# res = list(zip_longest(names, ages))
# print(res)

# res_dct = dict(zip_longest(names, ages))
# print(res_dct)

# numbers = [12, 8, 19, 22, 17]

# res = any(number > 20 for number in numbers)
# print(res)

# numbers = [12, 15, 7, 22, 35]

# res = any(number % 2 == 0 for number in numbers)
# print(res)

# numbers = [12, 14, 18, 22]

# res = all(map(lambda x: x > 10 and x % 2 == 0, numbers))
# print(res)


users = [
        {"name": "John", "age": 28, "role": "admin", "email": "john@example.com"},
        {"name": "Jane", "age": 35, "role": "user", "email": "jane@example.com"},
        {"name": "Alice", "age": 22, "role": "user", "email": "alice@example.com"},
        {"name": "Bob", "age": 40, "role": "user", "email": ""}
]
lst = []
for dct in users:
    lst.append(all(bool(x)for x in dct.values()))
res = any(x.get('role') == 'admin' for x in users)
print(lst)
print(res)

