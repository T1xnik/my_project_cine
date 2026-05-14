# sur = list(map(int, input().split()))
# sorted_sur = sorted(sur)
# sorted_main = sorted_sur[0:3]
# print(sorted_main)
#


students_grades = [
    ['Иван', [85, 92, 88, 90]],
    ['Мария', [92, 88, 85, 91, 90]],
    ['Петр', [80, 85, 82, 88]],
    ['Анна', [88, 90, 92, 87, 90]]
]
#
# students_grades[0][0] = students_grades[0][0][:len(students_grades[0][0])-1] + 'Ху'
# print(students_grades)

# students_grades[2][1] = students_grades[0][1][1:] + students_grades[0][1]
# print(students_grades)
students_grades[2][1][0] = 100
students_grades[2][1][-1] = 100
print(students_grades)