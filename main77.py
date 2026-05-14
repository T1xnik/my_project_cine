# {
#     'product': 'Телефон',
#     'customer': 'ИванИванов',
#     'address': 'Нальчик,Ленина,1,11',
#     'quantity': 2,
#     'price': 20000
# }

# orders = [order1, order2, order3, ...]

#Дата файлы//


RAW_DATA = """
Телефон;ИванИванов;Нальчик,Ленина,1,11;2;20000
Телевизор;ПетрПетров;Нальчик,Пушкина,2,22;1;50000
Микроволновка;АсланАсланов;Нальчик,Шогенцукова,3,33;3;10000
Ноутбук;ИванИванов;Нальчик,Ленина,1,11;1;60000
Планшет;МарияСидорова;Нальчик,Кешокова,4,44;2;30000
Наушники;ПетрПетров;Нальчик,Пушкина,2,22;4;5000
Монитор;АсланАсланов;Нальчик,Шогенцукова,3,33;1;25000
Клавиатура;ИванИванов;Нальчик,Ленина,1,11;2;4000
Мышь;МарияСидорова;Нальчик,Кешокова,4,44;3;3000
Принтер;ПетрПетров;Нальчик,Пушкина,2,22;1;20000
"""
def create_data(RAW_DATA):

    lst = RAW_DATA.split()

    orders = []
#Расфарсировка//
    for line in lst:
        order = {}
        order_lst = line.split(';')
        order['Product'] = order_lst[0]
        order['Customer'] = order_lst[1]
        order['Address'] = order_lst[2]
        order['Quantity'] = int(order_lst[3])
        order['Price'] = float(order_lst[4])
        orders.append(order)
    return orders
#Списки таваров
def show_lst_uniq_product(orders: list[dict]):
    st = set()
    for order in orders:
        st.add(order['Product'])
    print('Список уникальных товаров: ')
    for indx, products in enumerate(st):
        print(products)
#Проверка имени адреса товара
def check_build(orders: list[dict], name):
  """Customer: Имя
  Products: product,product
  address: address
  pay_check: check"""
  products = []
  address = None
  check = 0
  customer = None
  for order in orders:
      if name.lower() in order['Customer'].lower():
          # temp_d['customer'] = name
          products.append(order['Product'])
          address = order['Address']
          check += order['Quantity'] * order['Price']
          customer = order['Customer']
          break
      #Ошибка проверки
  if not check:
      return  'Пользователь не найдет'
  s = f'Customer: {name}\n'
  s += f'Adress: {address}\n'
  s += f'product: {'.'.join(products)}\n'
  s += f'Pay_check {check}\n'
  print(s)
  return s

def product_sale_info(orders: list[dict], product):
    quantity = 0
    anout = 0
    for order in orders:
        if order['Product'] == product:
            quantity += order['Quantity']
            anout += order['Quantity'] * order['Price']

    return quantity, anout


def main():
    orders = create_data(RAW_DATA)
#Console-GUI
    while True:
        print("""
Меню программы:
1 - Показать уникальные товары
2 - чек одного клиента
3 - Введите название продукта
0 - выход из программы
""")
# gui-настройка---
        choise_user = input('Ваш выбор: ')
        if choise_user == '0':
            print('Выходи дурень...')
            break
        elif choise_user == '1':
            show_lst_uniq_product(orders=orders)
        elif choise_user == '2':
            name = input('Введите фамилию заказчика: ')
            check = check_build(orders=orders, name=name)
            print(check)
        elif choise_user == '3':
            product = input('Введите название продукта: ')
            quantity, anout = product_sale_info(orders, product)
            print(f'Товар {product} продан в кол-ве {quantity} шт на сумму {anout}')
        else:
            print('В меню нет такого ответа')
main()

