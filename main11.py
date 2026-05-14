a = int(input("Введите первую сторону треугольника: "))
b = int(input("Введите вторую сторону треугольника: "))
c = int(input("кекс'))
if a + b > c and a + c > b and b + c > a:
    print("Треугольник существует.")
    if a == b == c:
        print("Это равносторонний треугольник.")
    elif a == b or a == c or b == c:
        print("Это равнобедренный треугольник.")

else:
    print(bool(a))
    print(bool(b))
    print(bool(c))

