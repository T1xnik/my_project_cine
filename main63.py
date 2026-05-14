squares = []
for i in range(1, 11):
    if i % 2==0:
        squares.append(i**2)

print(squares)

Сокращенный вид

squares = [i**2 for i in range(1, 11) if i % 2==0]
print(squares)







fructi = ["apple","banan","avokado","Mandarin","quiwi"]
length = []

for world in fructi:
    length.append(len(world))
    print(length)


key - programm


numbers = [1,2,3,4,5]
slovar = {}

for num in numbers:
    cub = num**3
    slovar[num] = cub

print(slovar)

2 - Var

numbers = [1,2,3,4,5]
slovar = {num: num**3 for num in numbers}

names = ["Игорь", "Семен", "Олег", "Игорь", "Рита", "Фигал", "Семен", "Олег", "КаннибалЛектор"]
num = {}

for num in name:
    uniq = names.count(num)
    uniq[num] = cont

print(uniq)






number = [1,1,1,1,2,2,2,2,2,3,3,3,4,4,4,5,5]
lol_PI = set()

for num in number:
    squr = num**2
    lol_PI.add(squr)

print(lol_PI)








str = "АБРАКАДАБРА"

uniq_set = set()

glas = 'аоеуи'

for letter in str:
    if letter in glas:
        uniq_set.add(letter)
print(uniq_set)

prices_usd = {"banan":0.5, "apple":0.7, "hleb":1000, "voda":8000}

rate = 90

prices_rub = {}
for item, price in prices_usd.items():
    prices_rub[item] = price*rate

print(prices_rub)


igrok = {"Тибард":100, "Дима":80, "Теммоев":20}

levels = {
    "Pro":100,
    "Normal":90-80,
    "LOX": 70-0,
}

score