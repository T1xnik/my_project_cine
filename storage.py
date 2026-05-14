import json
import os

def load_users(filename):
    if not os.path.exists(filename):
        with open(filename, 'w', encoding='utf-8') as file:
            file.write('[]')
            
    with open(filename, 'r', encoding='utf-8') as file:
        return json.load(file)
    
def dump_users(filename, users):
    with open(filename, 'w', encoding='utf-8') as file:
        json.dump(users, file)
    