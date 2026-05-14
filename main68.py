# Задача 1
print(" Прямоугольник")
n = int(input("Введите высоту прямоугольника: "))
m = int(input("Введите ширину прямоугольника: "))

for i in range(n):
    for j in range(m):
        print("*", end="")
    print()

# Задача 2
print("\nТреугольник чисел")
n = int(input("Введите высоту треугольника: "))

for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(j, end="")
    print()
