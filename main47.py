phone = input("Введите номер телефона: ")

if phone.startswith('+7') and phone[2] == '(' and phone[6] == ')' and phone[10] == '-' and phone[13] == '-':
    print("ДА")
else:
    print("НЕТ")
#2
expr = input("Введите арифметическое выражение: ")

result = eval(expr.replace(" ", ""))

print(result)
#3
nums = list(map(float, input("Введите вещественные числа через пробел: ").split()))

for i in range(len(nums)):
    if nums[i] < 0:
        nums[i] = -1.0

print(" ".join(map(str, nums)))