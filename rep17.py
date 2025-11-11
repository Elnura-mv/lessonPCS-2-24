diary = {
    "Математика": [5, 4, 5],
    "История": [3, 4],
    "Физика": [4, 4, 5]
}

while True:
    print("""
1. Посмотреть все предметы и оценки
2. Добавить предмет
3. Добавить оценку по предмету
4. Посчитать среднюю оценку по предмету
5. Посчитать общую среднюю оценку
6. Удалить предмет
7. Выйти
""")
    choice = input("Выберите действие: ")
    if choice == '1':
        for subject, grades in diary.items():
            print(f"{subject}: {grades}")
    elif choice == '2':
        subject = input("Введите название предмета: ").title()
        if subject not in diary:
            diary[subject] = []
            print(f"Предмет '{subject}' добавлен.")
        else:
            print("Такой предмет уже есть.")
    elif choice == '3':
        subject = input("Введите название предмета: ").title()
        if subject in diary:
            try:
                grade = int(input("Введите оценку (1-5): "))
                if 1 <= grade <= 5:
                    diary[subject].append(grade)
                    print(f"Оценка {grade} добавлена в '{subject}'.")
                else:
                    print("Оценка должна быть от 1 до 5.")
            except ValueError:
                print("Введите число!")
        else:
            print("Такого предмета нет.")
    elif choice == '4':
        subject = input("Введите название предмета: ").title()
        if subject in diary and diary[subject]:
            avg = sum(diary[subject]) / len(diary[subject])
            print(f"Средняя оценка по '{subject}': {avg:.2f}")
        else:
            print("Нет оценок или предмета не существует.")
    elif choice == '5':
        all_grades = [grade for grades in diary.values() for grade in grades]
        if all_grades:
            avg_all = sum(all_grades) / len(all_grades)
            print(f"Общая средняя оценка: {avg_all:.2f}")
        else:
            print("Оценок пока нет.")
    elif choice == '6':
        subject = input("Введите название предмета: ").title()
        if subject in diary:
            del diary[subject]
            print(f"Предмет '{subject}' удалён.")
        else:
            print("Такого предмета нет.")
    elif choice == '7':
        break


