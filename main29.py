# Легкие задачи:

# №1

my_txt = input("Введите строку: ")
print('@' in my_txt)

# №2

my_txt2 = input("Введите строку: ")
n = int(input("повторений: "))
print(my_txt2 * n)

# №3

number = int(input("Введите число: "))
print(number > 0)

# #4

word = input("Введите слово: ")
print(word, word, word)

# #5

my_txt3 = input("Введите строку: ")
print(my_txt3.count('а'))

# Средние задачи:

#1

names = input("Введите имена: ").split()
print(names[0], names[-1])

#2

my_txt4 = input("Введите строку: ")
print(my_txt4.startswith('Python'))

#3

numbers = [1, 2, 3, 4, 5]
numbers[1] = 100
print(numbers)

#4

my_txt5 = input("Введите строку: ")
print(my_txt5[1:-1])


# Тяжелые задачи:

#1

vernitidimy = input("Введите фамилию, имя и отчество через пробел: ").split()
print(f"{vernitidimy[0][0]}.{vernitidimy[1][0]}.{vernitidimy[2][0]}.")

#2

my_numbers = input("Введите два целых числа через пробел: ").split()
my_numbers = sorted(map(int, my_numbers))
print(f"{my_numbers[0]}, {my_numbers[1]}")



