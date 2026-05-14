# while True:
#     password = input('Введите пароль: ')
#
#     if password == '123':
#         print('Добро Пожаловать!')
#         break
#     print(" Не Верный Пароль! попробуйте снова!")
#



#
# matrix = [
#     [1,2,3,4,5],
#     [6,7,8,9,0]
# ]
#
# print(matrix[1][3])
# for row in matrix:
#     print(row)
#     for elem in row:
#         print(elem)
# for i in range(len(matrix)):
#     print(matrix[i])
#     for j in range(len(matrix)):
#         print(matrix[i][j])


# lst1 = [
#     [1, 2, 3, 4],
#     [2, 3, 4, 5],
#     [3, 4, 5, 6]
# ]

# lst2 = [
#     [1, 1, 1, 1],
#     [2, 2, 2, 2],
#     [3, 3, 3, 3]
# ]

# lst3 = []

# for i in range(len(lst1)):
#     print(f'Строка (row lst1) на {i+1} итерация', lst1[i])
#     print(f'Строка (row lst2) на {i+1} итерация', lst2[i])
#     temp_list = []
#     for j in range(len(lst1[i])):
#         print(f'{j} элемент из lst1', lst1[i][j])
#         print(f'{j} элемент из lst2', lst2[i][j])
#         temp_list.append( lst1[i][j] + lst2[i][j])
#     lst3.append(temp_list)
# print(lst3)



