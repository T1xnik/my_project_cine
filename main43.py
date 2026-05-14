# my_number = [1,2,3,4,5,6,7,8,9]
# my_str = 'python'
#for val in my_number:
 #   print(f'квадрат числа{val} = {val ** 2}')
   # if val % 2 == 0:
     #   print(f'число {val} четное')

# for val in my_str:
#     print(val)
#
# for i in range(10):
#     print(i)
#
# r = range(5, 10, 2)
# print(r)
# my_lst = list(range(5, 10, 2))
# my_str = str(range(5, 10, 2))
# print(my_lst)
# print(my_str)


# my_number = [1,3,4,7,5]
#
# for i in range(len(my_number)):
#     print( my_number[i] )

# number = []
# for i in range(1,11):
#     number.append(i ** 2)
#     print(number)

number = list(map(int, input().split()))
s = 0
for num in number:
    if num % 2 != 0:
        s += num
print(s)