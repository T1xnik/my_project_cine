def maxi(numbers_str):
    numbers = list(map(int, numbers_str.split()))
    maximum = numbers[0]
    
    for num in numbers:
        if num > maximum:
            maximum = num
            
    return maximum


input_data = "12 45 78 34 89 23"
print(maxi(input_data))  # 89
