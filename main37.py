# number = int(input('Введите число: '))
#
# if number > 0:
#     print('число положительное')
# else:
#     print('исло меньше')
#
# result = 'число положительное' if number > 0 else "Число отрицательное"
# print(result)
#
# number2 = int(input('введите число: '))
# result = 'положительное' if number2 > 0 else 'Отрицательное' if number2 < 0 else 'равно нулю'
# print(result)
#

# name = input('Ваше имя: ')
# print( f"Привет, {name if name else 'Незнакомец ЕПТ'}" )
#
# my_str = input()
# my_lst2 = my_str.split()
# sort_or_sorted = 'Имееться в списке!' if len(my_str) > 0 else 'Ничего нет'
# print(sort_or_sorted)

my_str = input('Введите слово: ')
my_str[::-1]
print(f'{"Полиндром"if my_str.lower() == my_str[::-1].lower() else 'на палиндром'}')