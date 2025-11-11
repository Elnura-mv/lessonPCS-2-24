# Задача: "Учёт заказов ресторана"
# Условие: Напиши программу, которая:
while True:
    print("""
    1. Добавляет заказ (блюдо, количество, цена)
    2. Показывает все заказы
    3. Ищет заказы по названию блюда
    4. Подсчитывает общую выручку
    5. Завершает работу по выбору пользователя""")
    choice = input("Выберите действие: ")
    if choice == '1':
        textUser = input("Что хотите добавить? ")
        dish = input("Какое блюдо хотите? ")
        qty = int(input("Сколько? "))
        price = int(input("цена? "))
        with open('orders.txt', 'w', encoding='utf-8') as file:
            file.write(f"{textUser}\n")
    elif choice == '2':
        with open('orders.txt', 'r', encoding='utf-8') as file:
            print(file.read())
    elif choice == '3':
        textUser = input("Что ищете? ")
        with open('orders.txt', 'r', encoding='utf-8') as file:
            for line in file:
                if textUser.lower() in line.lower():
                    print("Найдено,", line.strip())
                else:
                    print("Нет такой зааметки")