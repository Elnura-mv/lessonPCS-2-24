# Журнал класса
usl = """
 1. Показать всех учеников.
 2. Добавить ученика.
 3. Добавить предмет ученику.
 4. Добавить оценку по предмету ученика.
 5. Показать все предметы и оценки ученика.
 6. Посчитать среднюю оценку ученика.
 7. Посчитать общую среднюю оценку по всему классу.
 8. Выйти."""
students = {
    "Нурислам": {
        "Математика": [5, 4],
        "История": [3, 4]
    },
    "Арген": {
        "Физика": [4, 5],
        "Литература": [5]
    }
}
print(usl)
while True:
    req = input("Введите действие: ")
    if req == '1':
        for name, predmets in students.items():
            print(name)
            for pred, ball in predmets.items():
                print(f"   {pred}: {ball}")
    elif req == '2':
        name = input("Новый ученик: ").title()
        students[name] = {}
        print("Успешно добавлено ")
    elif req == '3':
        name = input("Какому ученику добавить предмет: ")
        predmet = input("Добавить предмет ученику: ")
        students[name][predmet] = []
        print("Успех")
    elif req == '4':
        name = input("Какому ученику добавить оценку: ")
        if name in students:
            predmet = input("Выбрать какому предмету: ")
            if predmet in students[name]:
                ball = int(input("Добавить оценку: "))
                students[name][predmet].append(ball)
                print("Успех")
            else:
                print("Нет такого предмета. Выберите 3 и добавьте предмет")
        else:
            print("Нет такого ученика")
    elif req == '5':
        name = input("Введите имя ученика: ").title()
        if name in students:
            print(f"\nОценки ученика {name}:")
            for subj, grades in students[name].items():
                print(f" {subj}: {grades}")
        else:
            print("Нет такого ученика.")
    elif req == '6':
        name = input("Введите имя ученика: ").title()
        if name in students:
            all_grades = [g for grades in students[name].values() for g in grades]
            if all_grades:
                avg = sum(all_grades) / len(all_grades)
                print(f"Средняя оценка {name}: {avg:.2f}")
            else:
                print("У ученика пока нет оценок.")
        else:
            print("Нет такого ученика.")
    elif req == '7':
        all_grades = [g for s in students.values() for grades in s.values() for g in grades]
        if all_grades:
            avg_class = sum(all_grades) / len(all_grades)
            print(f"Общая средняя оценка по классу: {avg_class:.2f}")
        else:
            print("В классе пока нет оценок.")
    elif req == '8':
        break