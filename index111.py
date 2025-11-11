usl = """
1. Спрашивает у пользователя имя ученика.
2. Если такого ученика нет → «Ученика нет в журнале».
3. Если есть → выводит:
• список всех предметов и среднюю оценку по каждому,
• общую среднюю оценку по всем предметам.
4. Если средняя оценка ≥ 4.5 → «Отличник»,
если ≥ 3 → «Хорошист», иначе → «Нужно подтянуть учёбу». 
"""
journal = {
    "Алиса": {"математика": [5, 4, 5], "русский": [4, 4, 3]},
    "Бек": {"математика": [3, 2, 4], "русский": [5, 5, 5]},
    "Дана": {"математика": [5, 5, 5], "русский": [4, 5, 4]}
}
def analyze_journal(journal):
    total_sum = 0
    total_count = 0
    while True:
        pupil = input("Введите имя ученика: ").title()
        if pupil == 'стоп':
            break
        if pupil not in journal:
            print("Такого ученика нет")
            return
        if pupil in journal:
            subjects = journal[pupil]
            for subject, grade in subjects.items():
                middle = sum(grade) / len(grade)
                print(f"{subject}: {middle:.2f}")
                total_sum += sum(grade)
                total_count += len(grade)
        overall = total_sum / total_count
        print(f"Общая средняя: {overall:.2f}")
        if overall >= 4.5:
            print("Отличник")
        elif overall >= 3:
            print("Хорошист")
        else:
            print("Нужно подтянуть учёбу")        

            
analyze_journal(journal)

        


