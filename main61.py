# my_set = {1, 2, 3}
# my_set.add(4)
# print(my_set)


s = input()
digits = set()

for i in s:
    if i.isdigit():
        digits.add(i)

if digits:
    print(sorted(digits))
else:
    print("НЕТ")

