call_count = 0

def count_calls():
    global call_count
    call_count += 1
    print(f"Функция вызвана {call_count} раз")

for i in range(5):
    count_calls()
    
    
    
    
    
    
######################################





logs = ()

def add_message(message):
    global logs
    logs = logs + (message,)

add_message("Start")
add_message("Processing")
add_message("Finish")

for msg in logs:
    print(msg)
    
    
    
    
    
    
    
###############################################






MIN_V = 10
numbers = [3, 12, 7, 25, 9, 18, 2]

def filter_num(nums):
    result = []
    for num in nums:
        if num > MIN_V:
            result.append(num)
    return result

filtere = filter_num(numbers)

print("Исходный:", numbers)
print("Числа", filtere)
