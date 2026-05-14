#import csv

#with open('student.csv', encoding='utf-8') as file:
#    reader = csv.reader(file)
#    students = list(reader)
#    print(students)

# import csv

# data = [
#     ["name", "age", "grade"],
#     ["Ivan", 20, 85],
#     ["Anna", 21, 90],
#     ["Petr", 19, 78]
# ]

# with open("output.csv", "w", newline="", encoding="utf-8") as file:
#     writer = csv.writer(file)
#     writer.writerows(data)

# import csv

# students = [
#     {"name": "Ivan", "age": 20, "grade": 85},
#     {"name": "Anna", "age": 21, "grade": 90},
#     {"name": "Petr", "age": 19, "grade": 78}
# ]

# with open("students_out.csv", "w", newline="", encoding="utf-8") as file:
#     fieldnames = ["name", "age", "grade"]
#     writer = csv.DictWriter(file, fieldnames=fieldnames)

#     writer.writeheader()
    # writer.writerows(students

# import csv

# students = [
#     {"name": "Ivan", "age": 20, "grade": 85},
#     {"name": "Anna", "age": 21, "grade": 90},
#     {"name": "Petr", "age": 19, "grade": 78}
# ]

# with open("students_semicolon_out.csv", "w", newline="", encoding="utf-8") as file:
#     writer = csv.DictWriter(
#         file,
#         fieldnames=["name", "age", "grade"],
#         delimiter=";"
#     )
#     writer.writeheader()
#     writer.writerows(students)
