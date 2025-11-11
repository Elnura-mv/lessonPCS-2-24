tasks = {
    'Сделать домашку': "не сделано",
    'Почистить зубы': "сделано",
}
while True:
    usl = """
    1. Посмотреть список дел.
    2. Добавить новое дело.
    3. Удалить дело по названию.
    4. Отметить дело как выполненное.
    5. Выйти."""
    print(usl)
    request = input("Выберите действие: ")
    if request == '1':
        for k,v in tasks.items():
            print(f"{k}: {v}")
    elif request == '2':
        new_task = input("Новое дело:").capitalize()
        status = "не сделано"
        tasks[new_task] = status
        print(tasks)
    elif request == '3':
        print(tasks)
        del_task = input("Удалить дело:").capitalize()
        if del_task in tasks:
            del tasks[del_task]
            print(tasks)
        else:
            print("нет такого дела")
    elif request == '4':
        print(tasks)
        reStatus = input("Название дела: ").capitalize()
        status = "сделано"
        if reStatus in tasks:
            tasks[reStatus] = status
            print("Успешно")
            
            

        
        
