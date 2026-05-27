
input_filename = "dz.txt"  
output_filename = "result.txt"  

try:
    with open(input_filename, 'r', encoding='utf-8') as input_file:
       
        lines = input_file.readlines()
    

    with open(output_filename, 'w', encoding='utf-8') as output_file:
        for line in lines:
            modified_line = line.replace('1', '0')
            output_file.write(modified_line)
    
    print(f"Файл успешно обработан. Результат сохранен в {output_filename}")
    
    print("\nСодержимое исходного файла:")
    with open(input_filename, 'r', encoding='utf-8') as f:
        print(f.read())
    
    print("\nСодержимое результирующего файла:")
    with open(output_filename, 'r', encoding='utf-8') as f:
        print(f.read())
        
except FileNotFoundError:
    print(f"Ошибка: Файл {input_filename} не найден!")
except Exception as e:
    print(f"Произошла ошибка: {e}")
