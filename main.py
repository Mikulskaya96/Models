from database import session
#from database import Session
from models import Customer, Product, Order
from sqlalchemy import func

def add_product():
    with Session() as session:
        try:
            name = input("Введите название продукта: ")
            price = float(input("Введите цену продукта: "))
            product = Product(name=name, price=price)
            session.add(product)
            session.commit()
            print("Продукт добавлен!")
        except Exception as e:
            session.rollback()
            print(f"Ошибка! {e}")

def make_order():
    customer_name = input("Введите имя клиента: ")
    customer = session.query(Customer).filter_by(name=customer_name).first()
    
    if customer is None:
        print("Клиент не найден!")
        return
    product_name = input("Введите название продукта: ")
    product = session.query(Product).filter_by(name=product_name).first()
    if product is None:
        print("Продукт не найден!")
        return
        
    quantity = int(input("Введите количество: "))
   # if product.price * quantity > customer.orders.count():
   #     print("Недостаточно средств!")
   #     return
    if product.stock < quantity:
        print(f"Недостаточно стока! В наличии: {product.stock}")
    order = Order(customer_id=customer.id, product_id=product.id, quantity=quantity)
    session.add(order)
    session.commit()
    print("Заказ оформлен!")

def sales_report():
    report = session.query(func.sum(Order.quantity * Product.price)).join(Product).all()
    print("Отчет по продажам:", report)

def search_products_by_price():
    min_price = float(input("Введите минимальную цену: "))
    max_price = float(input("Введите максимальную цену: "))
    products = session.query(Product).filter(Product.price.between(min_price, max_price)).all()
    for product in products:
        print(product.name, product.price)

while True:
    print("1. Добавить продукт")
    print("2. Оформить заказ")
    print("3. Отчет по продажам")
    print("4. Поиск продуктов по цене")
    choice = input("Введите номер команды: ")
    if choice == "1":
        add_product()
    elif choice == "2":
        make_order()
    elif choice == "3":
        sales_report()
    elif choice == "4":
        search_products_by_price()
    else:
        print("Неправильный номер команды!")
