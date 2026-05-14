# def create_info(name, age):
#     return f'name {name}\nage: {age}'

# create_info('bob', 21)

# a = create_info(21, 'RUT')
# print(a)

# b = create_info(age=21, name='BOB')
# print(b)


# products = {
#     "Яблоко": 100, 
#     "Банан": 80, 
#     "Виноград": 150
# }


# def apply_discount(products, discount=10):
#     dis_products = {}

#     for product in products:
#         original_price = products[product]
#         new_price = original_price * (1 - discount / 100)
#         products[product] = round(new_price, 2) 
#     return products
# print("список продуктов:", products)
# dis_products = apply_discount(products)
# print("Список скидки 10%:", dis_products)

# 'hello'

def check_password(password, chars="$%!?@#"):
    if len(password) < 8:
        print('password None/Win')
        
