# student = {
#     'name': 'Dima',
#     'age': 16,
#     'city': 'Nalchik'
# }

# print(student)
# print(hash('name'))
# 0
# 1
numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
total_sum = 0
for number in numbers:
    total_sum += number
print(f"Список чисел: {numbers}")
print(f"Сумма всех элементов: {total_sum}")

# 2
n_str = input("Введите целое число для расчета факториала: ")
n = int(n_str)
factorial = 1

if n < 0:
    print("Факториал определен только для неотрицательных целых чисел.")
elif n == 0:
    print(f"Факториал числа {n} равен 1.")
else:
    for i in range(1, n + 1):
        factorial *= i
    print(f"Факториал числа {n} равен {factorial}.")

# 3

my_list = [45, 12, 90, 5, 34, 78, 23, 67, 8, 55]

max_number = my_list[0]
min_number = my_list[0]

for number in my_list:
    if number > max_number:
        max_number = number
    if number < min_number:
        min_number = number

print(f"Список: {my_list}")
print(f"Наибольшее число: {max_number}")
print(f"Наименьшее число: {min_number}")

# 4

vanya_cities = ["Питер", "Ростов", "Саратов", "Нальчик"]
zhenya_cities = ["Питер", "Нальчик", "Москва", "Нижний Новгород"]

print("Города, которые посетили и Ваня, и Женя:")
for city in vanya_cities:
    if city in zhenya_cities:
        print(city)

# 5

ivan_scores = [4, 5, 3, 3, 5, 4]
total_score = 0
count = 0

for score in ivan_scores:
    total_score += score
    count += 1

average_score = total_score / count
print(f"Оценки Ивана: {ivan_scores}")
print(f"Средний балл Ивана: {average_score:.2f}")

# 6
names_list = ["Иван", "Анна", "Петр", "Алексей", "Мария", "Сергей", "Алина"]

print("Имена, не начинающиеся на 'А':")
for name in names_list:
    if not name.startswith('А'): 
        print(name)


# 7

names_list_2 = ["Иван", "Петр", "Мария", "Фатима", "Сергей", "Ольга"]

print("Имена до встречи с именем Фатима:")
for name in names_list_2:
    if name == "Фатима":
        break  # Прерываем цикл, когда находим нужное имя
    print(name)


# 8

list1 = [10, 20, 30] 
list2 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] 
list3 = [100, 1] 

def calculate_sum(numbers_list):
    total = 0
    for num in numbers_list:
        total += num
    return total
 
sum1 = calculate_sum(list1)
sum2 = calculate_sum(list2)
sum3 = calculate_sum(list3)

max_total_sum = sum1
list_with_max_sum = list1

if sum2 > max_total_sum:
    max_total_sum = sum2
    list_with_max_sum = list2

if sum3 > max_total_sum:
    max_total_sum = sum3
    list_with_max_sum = list3

print(f"Список с наибольшей суммой элементов: {list_with_max_sum}")
print(f"Наибольшая сумма: {max_total_sum}")