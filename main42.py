#1
number = int(input())

if number % 10 == 7:
    print("ДА")
else:
    print("НЕТ")

word = input()
#2
if ('t' in word) and ('h' in word) and ('o' in word):
    print("ДА")
else:
    print("НЕТ")
#3
k = int(input())

week = ["Понедельник", "Вторник", "Среда", "Четверг", "Пятница", "Суббота", "Воскресенье"]
print(week[(k + 6) % 7])