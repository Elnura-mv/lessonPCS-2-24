# 1. Спрашивает у пользователя, что он хочет заказать(несколько раз, пока не введёте стоп).
# 2. усли блюда нет в меню - выводит сообщение "Такого блюда нет".
# 3. Если есть - добавляет его цену к итоговой сумме.
# 4. В конце выводит:
#     список заказанных блюд,
#     итоговую цену.
  
def order(menu):
    total = 0
    ordered = []
    while True:
        item = input("Что закажете? ")
        if item == 'стоп':
            break
        if item in menu:
            # total = total + menu[item]
            total += menu[item]
            ordered.append(item)
            print(ordered)
        else:
            print('Такого блюда нет')
    print(f"Ваш заказ: {ordered}")
    print(f"Сумма: {total}")

menuList = {
    "бургер": 150,
    "пицца": 500,
    "салат": 200,
    "суп": 120,
    "чай": 50
}
# order(menuList)

def library_system(library):
    borrowed = []
    while True:
        item = input("Какую книгу хотите взять? ")
        if item == 'стоп':
            break
        if item in library:
            borrowed.append(item)
            library[item] -= 1
            print("Взяли", item)
        elif library[item] == 0:
            print("Эта книга закончилась")
        else:
            print('Такой книги нет')
    print("Ваши книги", borrowed)

        
library = {
    "Гарри Поттер": 3,
    "Властелин колец": 2,
    "Три мушкетёра":2
}
