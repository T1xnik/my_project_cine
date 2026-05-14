import json
path = "data.json"

with open(path, "r", encoding="utf-8") as file:
    data = json.load(file)
print(data)
# print(data)
# print(type(data))

students = [
    {"name": "Ivan", "average": 4.2},
    {"name": "Maria", "average": 4.8}
]

with open(path, "w", encoding="utf-8") as file:
    json.dump(students, file)
    
with open(path, "w", encoding="utf-8") as file:
    json.dump(students, file, indent=4, ensure_ascii=False)