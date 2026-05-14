
def wrapper():
    z = 111
    def inner():
        nonlocal z
        z += 444
        k = 222
        print(z + k)
        def func():
            nonlocal z
            z += 23456
            print('z = ', z)

        func()

    inner()

lst1 = [1,2,3]
lst2 = lst1.copy()
lst1.append(44)
lst2.append(55)
print(lst1)
print(lst2)

def create_student_info(n,a,s):
    # n = 'bob'
    # a = 16
    # s = [5,4,5,4,3,5]
    info = f'name: {n}\n'
    info +=  f'age: {a}\n'
    s.append(12)
    info += f'score: {s}\n'
    return info

lst_scores = [5,4,5,4,3,5]

info_student = create_student_info('bob',16,lst_scores)
print(info_student)
print(lst_scores)