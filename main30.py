# my_lst = [[1, 2, 3,], [4, 5, 6], [7, 8, 9]]
# print(my_lst[0][2])
#
grades = [
    [ 'Maria', [5 , 7, 8, 11] ],
    [ 'Viktor', [10, 10, 12, 10] ],
    [ 'Dmitri', [10, 3, 5, 12] ],
    [ 'Imran', [12, 10, 12, 11] ],
]
#
## Добавьте каждому студенту в список оценок в конец списка средний бал студента.

# sum4 = grades[0][1][0] + grades[0][1][1] + grades[0][1][2] + grades[0][1][3]
# print(sum4)
# sum3 = grades[1][1][0] + grades[1][1][1] + grades[1][1][2] + grades[1][1][3]
# print(sum3)
# sum2 = grades[2][1][0] + grades[2][1][1] + grades[2][1][2] + grades[2][1][3]
# print(sum2)
# sum1 = grades[3][1][0] + grades[3][1][1] + grades[3][1][2] + grades[3][1][3]
# print(sum1)
# summ = sum1 / 4
# summ1 = sum2 / 4
# summ2 = sum3 / 4
# summ3 = sum4 / 4
# print(summ)



info_Maria = f'{grades[0][0]}: {grades[0][1][0]} is {grades[0][1][-1]}'
info_Viktor = f'{grades[1][0]}: {grades[1][1][0]} is {grades[1][1][-1]}'
info_Dmitri = f'{grades[2][0]}: {grades[2][1][0]} is {grades[2][1][-1]}'
info_Imran = f'{grades[3][0]}: {grades[3][1][0]} is {grades[3][1][-1]} '
print(info_Maria)
print(info_Viktor)
print(info_Dmitri)
print(info_Imran)


grades[0][1].append(sum(grades[0][1]) / len(grades[0][1]))
grades[1][1].append(sum(grades[1][1]) / len(grades[1][1]))
grades[2][1].append(sum(grades[2][1]) / len(grades[2][1]))
grades[3][1].append(sum(grades[3][1]) / len(grades[3][1]))
print(grades)

