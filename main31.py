
digits = [[1, 3, 5], [2, 4, 6], [3, 5, 7]]
sub_lst = []
sub_lst.append(sum(digits[0]))
sub_lst.append(sum(digits[1]))
sub_lst.append(sum(digits[2]))
print(sub_lst)
my_lst = digits + [sub_lst]
print(my_lst)


my_lst = [5.4, 6.7, 10.4]
digs = list(map(int, input("Введите числа через пробел: ").split()))
my_lst.append(digs)
print(my_lst)
