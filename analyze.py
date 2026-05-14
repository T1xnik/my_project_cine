def older(data):
    max_old = 0
    name = None
    for n, a in data.items():
        if a > max_old:
            max_old = a
            name = n
    return max_old, name


def younger(data):
    min_old = 0
    name = None
    for n, a in data.items():
        if a < min_old:
            min_old = a
            name = n
    return min_old, name

def avg(data):
    return sum(data.values()) / len(data.values())

