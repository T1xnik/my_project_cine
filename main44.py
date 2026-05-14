#!5 = 1 * 2 * 3 * 4 * 5
# n = 5
# f = 1
# for i in range(1, n + 1):
#     f = f * i
#
# print(f)
# 1 * 2 = 2 * 3 = 6 * 4 = 24 * 5 = 120

##for i in range(1, 10):
##    print('*' * i)

# аналог .join()

##words = ["Python", "JavaScript", "C++", "Java", "TypeScript", "PHP", "Rust", "Go"]

##str_out = ' '.join(words)
##for word in words:
##    str += ' ' + word
##
##print(str.lstrip()) # Python JavaScript C++ Java TypeScript PHP Rust Go

##my_lst = [1, -2, 3, -4]
##
##for index, value in enumerate(my_lst):
##    if value < 0:
##        my_lst[index] = 0
##    if value > 0:
##        my_lst[index] = 1
##
##print(my_lst) # [1, 0, 1, 0]


##0 a
##1 b
##2 c
##3 d

##(0, 'a')
##(1, 'b')
##(2, 'c')
##(3, 'd')

# # Привет Мир - privet-mir
# # список замен для соответствующих русских букв
# t = ['a', 'b', 'v', 'g', 'd', 'e', 'zh',
#      'z', 'i', 'y', 'k', 'l', 'm', 'n', 'o', 'p',
#      'r', 's', 't', 'u', 'f', 'h', 'c', 'ch', 'sh',
#      'shch', '', 'y', '', 'e', 'yu', 'ya'
#      ]
#
# # кодовое значение для первой буквы этого списка
# start_index = ord('а')  # 1072
# print(f'start index: {start_index}')
# print(f'start index р: {ord('р')}')
# print(f'start index - индекс р = {start_index - ord("р") - start_index}')
# # зададим строку и переменную slug, где будем формировать строку на латинице
# title = "Программирование на Python - лучшее занятие"
# slug = ''
# #  преобразование в цикле, перебирая каждый символ исходной строки
# for s in title.lower():
#     if 'а' <= s <= 'я':
#         slug += t[ord(s) - start_index]
#     elif s == 'ё':
#         slug += 'yo'
#     elif s in ' !?:,.':
#         slug += '-'
#     else:
#         slug += s
# # удалим все подряд идущие символы дефиса
# while slug.count('--'):
#     slug = slug.replace('--', '-')
# # выводим результат
# print(slug)

str_in = 'trapapa papa trapa'

Fourr = []
len2 = len(str_in)
patern = len('pa')

for i in range(len2 - patern + 1):
    if str_in[i:i+patern] == 'pa':
        Fourr.append(i)
if Fourr:
    print(*Fourr)
else:
    print(-1)



