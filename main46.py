numbers_list = list(range(5, 21))
print(numbers_list)
#2
numbers_list = list(range(0, 100, 3))
print(numbers_list)
#3
n = int(input("Введите число n: "))
factor = 1

for i in range(1, n+1):
    factor *= i

print(f"Факториал числа {n}: {factor}")