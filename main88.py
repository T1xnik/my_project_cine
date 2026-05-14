import json
from pprint import pprint as pp

def create_data(pathname):
    with open(pathname, "r", encoding="utf-8") as file:
        return json.load(file)
    
def counter_books(data):
    return len(data)

def counter_available_books(data):
    count = 0
    for book in data:
        if book['available']:
            count += 1
    return count

def counter_books_lt(data, date):
    count = 0
    for book in data:
        if book['year'] < date:
            count += 1
    return count

def create_books():
    title = input('Введите название книги: ')
    author = input('Введите автора книги: ')
    year = int(input('Введите год выпуска книги: '))
    return {
        'title': title,
        'author': author,
        'year': year,
        'available': False
    }

def new_book_json(path,data, book):
    data.append(book)
    with open(path, 'w', encoding='utf-8') as file:
        json.dump(data, file, ensure_ascii=False, indent=4)
    print('Файл записан... ')
    
def analyze(data):
    books_count = counter_books(data)
    books_avsilbale_count = counter_available_books(data)
    books_lt_count = counter_books_lt(data, 2016)
    return books_count, books_avsilbale_count, books_lt_count
    
def main():
    path = 'data.json'
    data = create_data(path)
    bc, bac, blc = analyze(data)
    new_book = create_books()
    new_book_json(path, data, new_book)
    pp(bac)
    pp(bc)
    pp(blc)
    pp(new_book)
    
main()