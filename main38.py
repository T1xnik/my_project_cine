# count = 0
# while count < 5:
#     count += 1
# print(count)
#
# count = 0
# for i in range(5):
#     count += 1
#
# print(count)
#
# count = 10
# while count >= 0:
#     count += 1
# print(count)
#
# good_password = '1qaz'
# user_password = ''
#
# while good_password != user_password:
#     user_password = input('Введите пароль: ')
# print('Добро пожаловать!')
#
from importlib import reload
from zoneinfo import reset_tzpath

# n = int(input('Введите число'))
# m = int(input('Введите число'))
#
# while n < m:
#     print(n**2)
#     exit()
#

# n = 2
# m = 5
#
# while n <= m:
#     print(n ** 2)
#     n = n + 1
#

book_sell = float(int(input('Введите стоимость: ')))
n = 1

while n <= 10:
    print(book_sell * n)
    n += 1
   


    # book_sell = book_sell * 1
    # book_sell = book_sell * 2
    # book_sell = book_sell * 3
    # book_sell = book_sell * 4
    # book_sell = book_sell * 5
    # book_sell = book_sell * 6
    # book_sell = book_sell * 7
    # book_sell = book_sell * 8
    # book_sell = book_sell * 9
    # book_sell = book_sell * 10