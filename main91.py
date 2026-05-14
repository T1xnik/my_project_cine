
x = 10

def show():
    print(x)
    
def example():
    y = 5
    print(y)
    
total0 = 10

def add():
    print(total0)
    
    
totali = 10

def add1():
    totaly = totali + 5
    print(totaly)

add()


total2 = 10

def add2():
    global total2
    total2 = total2 + 5
    print(total2)

add()


name = 'bob'
age = 21

def create_info(name, age):
    return f'Name {name}\nAge: {age}'
    