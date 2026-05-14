number1 = int(input("Введите первое число: "))
number2 = int(input("Введите второе число: "))
number3 = int(input("Введите третье число: "))
a = number1 > 0 or number2 > 0 or number3 > 0
print(a)

number = int(input("Введите целое число: "))

if number % 2 == 0:
    print(f"Число {number} является чётным.")
else:
    print(f"Число {number} является нечётным.")


