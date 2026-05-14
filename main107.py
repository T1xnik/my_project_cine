import os
from password_generate import generate_password
from storage import load_users, dump_users

def user_exists(users, user):
    for u in users:
        if user['login'] == u['login']: 
            return True
    return False

def main():
    path_users = 'users.json'
    users = load_users(path_users)
    user = {
        'login': input('Введите логин: '),
        'password': generate_password()
    }
    if not user_exists(users, user):
        users.append(user)
        dump_users(path_users, users)
        print(f"Login: {user['login']}\nPassword: {user['password']}")
    else:
        print(f'Пользователь с таким логином ({user['login']}) существует')
    
main()