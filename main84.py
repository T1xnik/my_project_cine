import csv
from pprint import pprint

def create_data(path_file):
    with open(path_file, 'r', encoding='utf-8') as f:
        reader = csv.DirctReader(f, delimiter=';')
        return list(reader)

def main():
    path = 'data.csv'
    data = create_data(path)
    pprint(data)
    
main()