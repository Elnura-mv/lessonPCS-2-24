menu_food = {
    "Плов": 250,
    "Манты": 300,
    "Лагман": 280,
    "Шашлык": 400,
    "Бешбармак": 500
}
menu_drinks = {
    "Чай": 50,
    "Кофе": 120,
    "Кымыз": 150,
    "Айран": 80,
    "Сок" : 100
}
cart = [] # Ваша корзина куда кладётся стоимость заказов
while True:
    req = int(input('1. Показать меню блюд\n2. Показать меню напитков\n3. Заказать блюдо\n4. Заказать напиток\n5. Показать корзину и итоговую сумму\n6. Выйти\nВыберите действие:'))
    if req == 1:
        for k,v in menu_food.items():
            print(f"{k}: {v} cом")
    elif req == 2:
        for k,v in menu_drinks.items():
            print(f"{k}: {v} cом")
    elif req == 3:
        print(menu_food)
        name_food = input("Какое блюдо хотите?").title()
        if name_food in menu_food:
            cart.append(menu_food[name_food])
            print(cart)
    elif req == 4:
        print(menu_drinks)
        name_drink = input("Какой напиток хотите?").title()
        if name_drink in menu_drinks:
            cart.append(menu_drinks[name_drink])
            print(cart)
    elif req == 5: 
        print("В корзине", len(cart))
        total = sum(cart)
        print("Общая сумма:", total) 
    elif req == 6:
        print("Спасибо что посетили")
        break


# Вам нужно написать программу "Библиотека"
# В библиотеке книги хранятся по категориям (жанрам).
# Программа должна уметь:
# 1. Показать все категории и книги (вывести на экран все жанры и книги внутри них с авторами).
# 2. Добавить книгу: пользователь вводит категорию, название и автора книги. Если категории ещё нет - создать её. Если книга уже есть в этой категории - сообщить об этом.
# 3. Удалить книгу: пользователь вводит категорию и название книги. Если такой книг нет, вывести об ошибке
# 4. Найти книгу по названию: программа должна показать автора и категорию книги.
# 5. Показать все книги определённого автора.
# 6. Показать общее количество книг в библиотеке.
# 7. Выход из программы.
library = {
    "Роман": {"Война и мир": "Толстой"},
    "Фантастика": {"Мастер и Маргарита": "Булгаков"},
    "Поэзия": {"Евгений Онегин": "Пушкин"}
}
rep = input("1-показать библ, 2-добаить книги, 3-удалить книгу\n4-найти книгу, 5-автор книг, 6-количество, 7-выйти: ")
if rep == '1':
    for key, value in library.items():
        print(key, value)
elif rep == '2':
    category = input("Введите жанр: ")
    title = input("Введите названия книги: ")
    author = input("Введите автора: ")
    if category in library:
        library[category][title] = author
        print("Успешно добавлен")
elif rep == '3':
    category = input("Введите жанр: ")
    title = input("Введите названия книги: ")
    if category in library and title in library:
        del library[category][title]
        print("Успешно удалён")
    else:
        print("нет такого")
elif rep == '4':
    title = input("Введите название книги: ")
    found = False
    for category, books in library.items():
        if title in books:
            print(f"Найдена: {title} - {books}")
            found = True
    if not found:
        print("Нет такой книги")
elif rep == '5':
    author = input("Введите автора: ")
    found = False
    for category, books in library.items():
        for title, auth in books.items():
            print(f"{title} категория: {category}")
            found = True
    if not found:
        print("У автора нет книг в библиотеке")
elif rep == '6':
    total = 0
    for books in library.values():
        total+=len(books)
    print('Всего в библиотеке: ', total, 'книг')
else:
    print("Неверный ввод! Вы должны выбрыть от 1го до 6ти")

    

    
