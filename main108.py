import random
import string

def generate_password():
    chars = string.ascii_letters + string.punctuation
    len_password = random.randint(8, 10)
    password = ''
    for _ in range(len_password):
        password += random.choice(chars)
    return password

def main():
    login = input('Введите ник: ')
    password = generate_password()
    print(f'login: {login}\nPassword: {password}')

main()