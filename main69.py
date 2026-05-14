#gfggfgfgfggfggfgfgfgfgfggfgfgfgfgfgfggfgfgfgfgffg
def create_info(name, age):
    return {"name": name, "age": age}

info = create_info("Alice", 30)
print(info)
#fdfdfdfdfdfdfdfdfdfdfdfdfdffdfdfdfdfddfdfddfdfd
info = create_info('bob', 21)
print(info)

info = create_info(age='21', name='Dima')
print(info)
#gfgfgfggfgfggfgfgfggfgfgfgfggfggfgfgfgfgffgfg

def create_student(name, age, subject='python', score=5, status=True):
    return f"""
Имя: {name}
Возраст: {age}
Предмет: {subject}
Оценка: {score}
Статус: {'Студент' if status else 'Отчислен'}
"""

# std = create_student(
#     'Tibard',
#     16,
#     score=5,
#     subject='computer science',
#     status=True
# )
# print(std)

# std = create_student(name='bob', age='52', 'python')               #Ошибка

std1 = create_student('tim', 32)
std2 = create_student('bool', 35, score=4)
std3 = create_student('fiiin', 320, status=False)
print(std1, std2, std3)


