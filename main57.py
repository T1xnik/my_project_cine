##lst = []
##for i in range(3):
##    temp = []
##
##    
##    for j in range(3):
##        temp.append(0)
##
##lst.append(temp)

##lst = [ [] for i in range(3)]
##print(lst)
##lst = [ [ 0 for j in range(3) ] for i in range(3)]
##print(lst)

##lst = []
##
##lst = [ [  j+i for j in range(3) ] for i in range(3) ]
##
##print(lst)

#Квадратная матрица
##matrix = [
##    [1,0,0],
##    [0,1,0],
##    [0,0,1]
##    ]
##n = 3
####for i in range(n):
####    matrix[i][i] = i + 1
##lst = [[ (i + 1) if  j == i else 0 for j in range(n)]for i in range(n)]
##print(lst)

student = {
    'name': 'Bob',
    'age': 19,
    'city': 'Magadan',
##    'scores': [5, 4, 5, 3, 5, 4],
    'score_math': 5,
    'score_python': {
        'name': 'Alex',
        'score1': 10,
        'score2': 9
    }
}
##print(student)
##print(hash('name'))

lst = [1,2,3,4,5,6,7,8,0,9]
print(hash('score_python'))

##n_dct = {
##    1: 'scacac',
##    (2,3,4): 123,
##    '432': True
##    }

print(f'Привет, { student['name'] }')
# student['gender'] # Нельзя орбащаться еще к несуществующему ключу
student['gender'] = 'male'
student['name'] = 'Alex'
print(student.get('gender'))
print(f"Ваш пол: {student.get('gender', 'Пол неизвестен')}")
student.setdefault(' group ', ' rpo1-25/2 ')
student.setdefault(' student_killed ', ' with_knife ')
print(student)
student.setdefault('group', 'kgit-25')
print(student)

val = student.popitem()

print(val)
print(student)

del student['gender']
print(student)

print( student.keys() )
for key in student.keys():
    print(key)

print( student.values() )
for val in student.values():
    print(val)

print( student.items() )
for item in student.items():
    print(item)

for key, value in student.items():
    print(f'ключ: {key}, Значение: {value}')
