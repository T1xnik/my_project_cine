my_string = input("Введите фильмы через пробел: ")
film_list = my_string.split()
num_films = len(film_list)
print(num_films)

#2

my_string2 = input("Введите города через пробел: ")
city_list = my_string2.split()
city_list.insert(0, "Санкт-Петербург")
print(*city_list)

#3

input_string = input("Введите числа через пробел: ")
number_list = list(map(int, input_string.split()))
if len(number_list) >= 2:
    number_list[0], number_list[-1] = number_list[-1], number_list[0]
print(*number_list)