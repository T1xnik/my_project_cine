# s = '12 13 21 32 24 43' 
# lst1 = s.split()
# print(lst1)

# s4 = ' ; '.join()
# print(s4)

# s5 = 'python'
# s6 = '313'
# s7 = s5 + s6
# print(s5.isalpha())
# print(s6.isdigit())
# print(s7.isalnum())
# print(s.isspace())

str_in = 'gforcE'
defoult_str = str_in.replace(str_in[0], 'G')
defoult_str1 = defoult_str.replace(str_in[-1], 'e')
defoult_str2 = defoult_str1.replace(str_in[2:-3], '1')
print(defoult_str2)