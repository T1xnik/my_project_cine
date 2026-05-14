second = int(input())

next_second = 0 if second == 59 else second + 1

print(next_second)
#2
summ = 0

while True:
    number = int(input())
    summ += number
    if number == 0:
        break

print(summ)