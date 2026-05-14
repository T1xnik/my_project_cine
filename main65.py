# def sum_numbers(a: int, b: int):
#     return a + b

# sum_numbers(3, 4)

# def plus_one(lst: list):
#     for i, el in enumerate(lst):
#         lst[i] = el + 1

#     return lst

# a = plus_one([1, 2, 3])


# def is_even(a):
#     return a % 2 == 0


# while True:
#     a = int(input())
#     if a == 1:
#         break
#     if is_even(a):
#         print(a)

def check_status(orders):
    not_del = []

    for order, status in orders.items():
        if status != "доставлен":
            not_del.append(order)

    if len(not_del) == 0:
        return "Все заказы доставлены"
    return not_del


d = {
    'A2b3': "доставлен",
    'x7Y4': "ожидание",
    'c1D8': "доставлен",
    '9eF0': "доставлен",
    'z3Q1': "доставлен",
}

print(check_status(d))

