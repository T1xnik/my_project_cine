from functools import reduce




a = lambda x: x ** 2

print(a(48))

b = lambda x,y: x ** y
print(b(5, 3))

lst = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10']
lst = list(map(lambda x: '0' + x, lst))
print(lst)


lst = [1, 4, 6, 2, 5, 8, 10]
lst = list(filter(lambda x: x % 2 == 0, lst))
print(lst)

lst = ['1', '2', '3', '4', '6', '9', '7']
lst = list(filter(lambda x: isinstance(x, str), lst))
print(lst)

lst = [2, 1, 4, 3, 6, 9, 0, 6]
a = sorted(lst)
print(a)

lst = [(1, 0), (2, 3), (1, 1), (9, 0)]
lst = sorted(lst, key=lambda x: x[1])
print(lst)

lst = ['a', 'abc', 'ab', 'abcd']
lst = sorted(lst, key=lambda x: len(x))
print(lst)


products = [
    {"name": "apple", "price": 30},
    {"name": "banana", "price": 20},
    {"name": "cherry", "price": 60},
    {"name": "date", "price": 80},
]
products = list(map(lambda p: {**p, "name": p["name"].capitalize()}, products))
print(products)

