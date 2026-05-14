def calculator():
    print("=== КАЛЬКУЛЯТОР ===")
    print("Введите два числа и операцию")
    
    try:
        num1 = float(input("Первое число: "))
        operation = input("Операция (+, -, *, /): ")
        num2 = float(input("Второе число: "))
        
        if operation == '+':
            result = num1 + num2
        elif operation == '-':
            result = num1 - num2
        elif operation == '*':
            result = num1 * num2
        elif operation == '/':
            if num2 == 0:
                print("Ошибка: деление на ноль!")
                return
            result = num1 / num2
        else:
            print("Ошибка: неизвестная операция!")
            return
        
        print(f"\nРезультат: {num1} {operation} {num2} = {result}")
    
    except ValueError:
        print("Ошибка: введите корректное число!")

if __name__ == "__main__":
    calculator()
