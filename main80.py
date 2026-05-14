# nums = [5, 10, 15, 20]
# lst = list(map(lambda x: 10 + x, nums))
# print(lst)

# product = ['apple', 'cat', 'banana', 'dog', 'kiwi']
# lst = sorted(filter(lambda x: len(x) > 4, product))
# print(lst)


# nums = [1, 2, 3, 4, 5, 6, 7, 8]
# lst = list(map(lambda x: x * 2 if x % 2 == 0 else x, nums))
# print(lst)

users = {
    "Alice": 25,
    "Bob": 17, 
    "Charlie": 19, 
    "David": 15
}
lst = list(dict(filter(lambda x: x[1] > 18, users.items())))
print(lst)