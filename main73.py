# def create_choto(string,tag='h1'):

#     return f'ter <{tag}>{string}</{tag}>'

# b= create_choto('Helo Python', tag='h1')

# print(b)

# def sum_numbers(*args):
#     print(type(args))
#     s = 0
#     for elem in args:
#         s += elem
#     return sum(args)

# res = sum_numbers(2, 3, 6, 7, 4, 6, 9, 10)
# print(res)

# def create_info(**kwirst):
#     print(type(kwirst))
#     s = ''
#     for key, val in kwirst.items():
#         s += f'{key}: {val}\n'
#     return s
# a = create_info(name='bob', age=21, score='5')
# print(a)




# def create_info_student(name, *args, age = 16, **kwargs):
#     avg_score = sum(args) / len(args)
#     s = f'name: {name}\nage: {age}\navg: {avg_score}\n'
#     if kwargs.get('status'):
#         s += f'status: student\n'
#     return s

# student1 = create_info_student(
#     'bob',
#     5, 3, 5, 3, 5, 3,
#     status=True,
#     subject='python'
# )
# print(student1)

# def create_student(*args, **kwargs):
#     print(args)
#     print(kwargs)

def sum_numbers(*args):
    s = 0
    for elem in args:
        s += elem
    return sum(args)
a = sum_numbers(2, 4, 6, 8, 3, 5)
print(a)
