import string
import random
import json

def generate_password():
    chars = string.ascii_letters + string.punctuation
    len_password = random.randint(8, 10)
    password = ''
    for _ in range(len_password):
        password += random.choice(chars)
    return password


def dump_users(filename, users):
    with open(filename, 'w', encoding='utf-8') as file:
        json.dump(users, file)