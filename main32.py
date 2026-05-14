# number = int(input("Введите число: "))
#
# if number > 0:
#     print(f'число {number} положительное')
# else:
#     print(f'число {number} отрицательное')
#
#
# print('конец программы!')
#
# word = input('Введите строку')
#
# if 'python' in word:
#     print('Да есть!')
# else:
#     print('Нету!')

# numbers = int(input('напиши число: '))
# if numbers >= 0:
#     print('да больше или равна нулю!')
# else:
#     print('отрицательная')


digits_lst = list(map(int, input('Введите числа : ').split()))
if 7 in digits_lst:
    print('Есть число!')
else:
    print('нет числа!')

