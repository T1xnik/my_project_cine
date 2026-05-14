# n = int(input('Введите число: '))
# s = 0
#
# while n >= 1:
#     print(n)
#     s += 1/n
#     n -= 1
#
# print(f'Сумма от 1 до {n} ровна {s}')
sum = 0
while True:
    number = int(input('Введите число число: '))
    if number == 0:
        break
    sum += number

print(f'Сумма всех чисел {sum}')