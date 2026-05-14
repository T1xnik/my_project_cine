numbers = [1, 2, 3, 4, 5]
summ = sum(numbers)
print(summ)

#2
name = input("Введите имя: ")
ozenka = input("Введите оценку: ")

student = {
    "имя": name,
    "оценка": ozenka
}

print(f"{student['имя']} получил оценку {student['оценка']}")

#3
numbers = [5, 10, 15]

for i in range(len(numbers)):
    numbers[i] += 10

print(numbers)  
