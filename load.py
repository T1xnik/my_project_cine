import json

def load_data(path_file):
    with open(path_file, 'r', encoding='utf-8') as file:
        return json.load(file)
    
if __name__ == '__main__':
    from constants import PATH_FILE as path
    print(load_data(path))