# number_nice = int(input())
# if number_nice <= 60:
#     print(number_nice ,'Ну очень')
# elif number_nice <= 74:
#     print(number_nice, 'не плохо')
# elif number_nice <= 89:
#     print(number_nice, 'Хорошо')
# elif number_nice <= 100:
#     print(number_nice, 'отлично')
from idlelib.pyshell import restart_line
#
# month_number = int(input("Введите номер месяца (от 1 до 12): "))
# if month_number in [12, 1, 2]:
#     season = 'Зима'
# elif month_number in [3, 4, 5]:
#     season = 'Весна'
# elif month_number in [6, 7, 8]:
#     season = 'Лето'
# elif month_number in [9, 10, 11]:
#     season = 'Осень'
# else:
#     print('Ошибка: неверный номер месяца.')
#     exit()
# print(f'Это {season}.')

a = float(input("Введите длину первой: "))
b = float(input("Введите длину второй: "))
c = float(input("Введите длину третьей: "))
if a + b > c and a + c > b and b + c > a:
    print("Да, Тибард все равно долбоеб")
else:
    print("Нет, Тибард долбоеб")