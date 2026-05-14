# def show_result(*args, multiply=2, **kwargs):
#     if kwargs.get('status') == 'pow':
#         lst = [i ** multiply for i in args]
#     else:
#         lst = [i + multiply for i in args]
#     return lst
# a = show_result(1,2,3,4,56,7,8,0, status='pow')
# b = show_result(2,4,6,42, multiply=5)
# print(b)
# print(a)

# def show_info(*args):
#     tp = ()
#     for elem in args:
#         if isinstance(elem, str):
#             tp += (elem, )
#     return tp
# a = show_info('hello', 123, 'world', 123)
# print(a)



#Решено!!!!

# def info_cigan(**kwargs,):
#     lst = []
#     for val in kwargs.items():
#         if isinstance(val, str):
#             lst += (val, )

#     return lst
# a = info_cigan(a=10, b='hello', c=3.14, d='World')
# print(a)

def sSpice_Rouse(*args):
    str_info = ()
    for elem in args:
        if len(elem) >= 4
        