my_str = input('Введите в строку')
print(my_str.find('world'))
my_str2 = input('OOOOO: ')
number1, number2, number3 = my_str2.split()
print(number1.rjust(3, '0'))
print(number2.rjust(3, '0'))
print(number3.rjust(3, '0'))

my_str8 = 'rorororoo fefwefew rwerwr rwrrewr wrwrerew werwrwr rw wrwerw'
print( my_str8.count(' ') + 1)