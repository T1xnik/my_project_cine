# line = []
# for _ in range(4):
#     lines = input().strip()
#     words = lines.split()
#     line.append(words)
# print(line)

#2

my_str = []
for _ in range(3):
    row = list(map(int, input().split()))
    my_str.append(row)
last_column = [row[-1] for row in my_str]
print(' '.join(map(str, last_column)))