usl = """
1. Позволяет пользователю покупать билеты (ввод названия фильма).
2. Если фильма нет → «Такого фильма нет в кинотеатре».
3. Если билетов нет → «Билеты на этот фильм закончились».
4. Если есть → спросить количество билетов.
• Если мест меньше, чем хочет пользователь → вывести «Недостаточно билетов».
• Иначе уменьшить количество мест, добавить в корзину и увеличить сумму покупки.
5. Если сумма покупки превышает 1000 сом, добавить скидку 10%.
6. В конце вывести:
• список купленных билетов,
• итоговую сумму (с учётом скидки).
"""
cinema = {
    "Аватар": {"цена": 400, "места": 5},
    "Дюна": {"цена": 350, "места": 3},
    "Шрек": {"цена": 200, "места": 10},
    "Чебурашка": {"цена": 250, "места": 4}
}
def cinema_booking(cinema):
    cart = {}  
    total = 0  
    while True:
        movie = input("Введите название фильма: ").title()
        if movie == 'стоп':
            break
        if movie not in cinema:
            print("Такого фильма нет в кинотеатре")
            continue
        if cinema[movie]["места"] == 0:
            print("Билеты на этот фильм закончились")
            continue
        try:
            count = int(input("Сколько билетов хотите купить? "))
        except ValueError:
            print("Введите число")
            continue
        if count > cinema[movie]["места"]:
            print("Недостаточно билетов")
            continue
        cinema[movie]["места"] -= count
        cart[movie] = cart.get(movie, 0) + count
        total += cinema[movie]["цена"] * count
        print(f"Вы купили {count} билетов на фильм '{movie}'")
        if total > 1000:
            discount = total * 0.1
            total -= discount
            print(f"\nСкидка 10% (-{discount} сом)")
            print("\n--- Итог покупки ---")
        if cart:
            print("Купленные билеты:")
            for movie, count in cart.items():
                print(f"{movie}: {count} шт.")
            print(f"Общая сумма: {total} сом")
        else:
            print("Вы ничего не купили")
cinema_booking(cinema)
