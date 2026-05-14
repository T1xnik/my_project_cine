def calc(line):
    a, op, b = line.split()
    return line, int(a) + int(b) if op == '+' else int(a) - int(b)