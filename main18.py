my_str = 'python'
number = 51
print( len(my_str) )

print( my_str[0] )
print( my_str[1] )
print( my_str[2] )
print( my_str[3] )
print( my_str[4] )
print( my_str[5] )

print(type(len(my_str)))
print(my_str[len(my_str) - 1])

my_str2 = "Python is bitch!"
print( my_str2[0:6]  )
print( my_str2[7:]  )
print( my_str2[:6]  )
print( my_str2[::2] )

my_str3 = 'python FUCK'
my_str3 = 'd' + my_str3[1:]
print(my_str3)
