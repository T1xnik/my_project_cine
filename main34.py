# m, n = map(int, input().split())
#
# if m % n == 0:
#     print(m //0 n)
# else:
#     print(f"{m} на {n} нацело не делится")

a, b, c = map(int, input('Напиши 3 числа: ').split())
if a**2 + b**2 == c**2:
    print('YES')
else:
    print('NO')