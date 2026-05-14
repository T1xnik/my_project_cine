# my_lst = [1,2,3,4,5]
# isEven = False
# for elem in my_lst:
#     if elem % 2 == 0:
#         print(f"Четное элементы, {elem}")
#         isEven = True
#         break
# if not isEven:
#     print('Нет четных чисел!')
# # else:
# #     print('Нет четных чисел!')

# my_number = int(input('Введиет Even - Число: '))
#
# for i in range(1, my_number + 1):
#     if i % 7 == 0:
#         print(f'Число кратное 7')
#         break
#     if i % 2 == 0:
#         print(f'Четное число {i}')

# n = int(input('Число n - '))
#
# for i in range(1, n):
#     if i % 3 == 0:
#         continue
#     print(i)


# numbers = int(input('Введите числа: '))
# for i in range(1, numbers):
#     if i % 2 == 0:
#         continue
#     print(i)

# frut = ['Яблоко', 'банан', 'апельсин', 'киви', 'маракуя', 'гуава']
# for i in frut:
#     if 'а' in i:
#         continue
# print(i)

my_lst = input()

for i in my_lst:
    if 'ц' or 'Ц' in i:
        print('Буква "Ц" есть')
        break
else:
    print('Буква ц не найдена!')




