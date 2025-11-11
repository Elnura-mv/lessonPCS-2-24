# Библиотека
# 1. Посмотреть все книги.
# 2. Добавить новую книгу.
# 3. Удалить книгу по наванию.
# 4. Взять книгу (меняется статус на выдана).
# 5. Вернуть книгу (меняется статус на доступна).
# 6. Показать все доступные книги.
# 7. Выйти
library = {
    "Война и мир": ["Л.Толстой", "Доступна"],
    "Преступление и наказание": ["Ф.Достоевский", "Доступна"],
    "Мастер и Маргарита": ["М.Булгаков", "Выдана"]
}
while True:
    usl = """
    1. Посмотреть все книги.
    2. Добавить новую книгу.
    3. Удалить книгу по наванию.
    4. Взять книгу (меняется статус на выдана).
    5. Вернуть книгу (меняется статус на доступна).
    6. Показать все доступные книги.
    7. Выйти."""
    print(usl)
    request = input("Выберите действие: ")
    if request == '1':
        for book,v in library.items():
            print(f"Книга: {book}. Автор - {v[0]}. Статус: {v[1]}")
    elif request == '2':
        new_book = input("Новая книга:").capitalize() 
        author = input("Автор книги: ")
        library[new_book] = [author, "Доступна"]
        print(f"Книга '{new_book}' добавлена в библиотеку.")
    elif request == '3':
         print(library)
         del_book = input("Удалить книгу:")
         if del_book in library:
            del library[del_book]
            print(library)
         else:
            print("нет такого дела") 
    elif request == '4':
        for book, status in library.items():
            print(f"Книга: {book} Статус: {status[1]}")
        re_book = input ("Изменить статус книги: ")
        if re_book in library:
            if library[re_book][1] == "Доступна":
                library[re_book][1] ='Выдана'
                print(f"Книга {re_book} выдана")
            else:
                print('Уже выдана')
    elif request == '5':
        for book, status in library.items():
            print(f"Книга: {book} Статус: {status[1]}")
        re_book = input ("Изменить статус книги: ")
        if re_book in library:
            if library[re_book][1] == "Выдана":
                library[re_book][1] ='Доступна'
                print(f"Книга {re_book} доступна")
            else:
                print('Нет такой книги')
    elif request == '6':
        for name, info in library.items():
            if info[1] == 'Доступна':
                print(name)
    elif request == '7':
        break    




           