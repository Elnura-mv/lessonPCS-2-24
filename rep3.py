store = {
    "Хлебобулочные": {"Хлеб": 30, "Булочка": 20},
    "Мясо": {"Курица":  150, "Говядина": 700},
    "Напитки": {"Сок": 100, "Вода": 30}
}
cart = []
while True:
    usl = """
    1. Показать все товары.
    2. Добавить товар в корзину.
    3. Удалить товар из корзины.
    4. Показать корзину и итоговую сумму.
    5. Найти самый дорогой и самый дешёвый продукт.
    6. Количество товаров в магазине.
    7. Выйти."""
    print(usl)
    request = input("Выберите действие : ")
    if request == '1':
        for category, products in store.items():
            print(category)
            for product, price in products.items():
                print(f'.   {product} - {price} сом')
    elif request == '2':
        for category in store:
            print(category)
        category = input("Выберите категорию: ").title()
        if category in store:
            print("товары в категории", category)
            for product, price in store[category].items():
                print(f"   -  {product}: {price}сом")
            product = input("Введите название товара").title()
            if product in store[category]:
                cart.append((product, store[category][product]))
                print (cart)
                print(f"{product} добавден в корзину")
            else:
             print("нет такого товара")       
        else:
            print("нет такой категории")
    elif request == '3':
        if not cart:
            print("Корзина пуста.")
        else:
            print("Товары в корзине:")
            for i, (product, price) in enumerate(cart, start=1):
                print(f"{i}. {product} - {price} сом")
            try:
                num = int(input("Введите номер товара для удаления: "))
                removed = cart.pop(num - 1)
                print(f"{removed[0]} удалён из корзины.")
            except ValueError:
                print("Некорректный выбор.")
    elif request == '4':
        if not cart:
            print("Корзина пуста.")
        else:
            print("\nКорзина:")
            total = sum(price for _, price in cart)
            for product, price in cart:
                print(f" - {product}: {price} сом")
            print(f"Итого: {total} сом")
    elif request == '5':
        all_products = {p: pr for cat in store.values() for p, pr in cat.items()}
        most_expensive = max(all_products.items(), key=lambda x: x[1])
        cheapest = min(all_products.items(), key=lambda x: x[1])
        print(f"Самый дорогой: {most_expensive[0]} - {most_expensive[1]} сом")
        print(f"Самый дешёвый: {cheapest[0]} - {cheapest[1]} сом")
    elif request == '6':
        total_count = sum(len(products) for products in store.values())
        print(f"Всего товаров в магазине: {total_count}")
    elif request == '7':
        print("Выход из программы. Спасибо за покупку!")
        break


        