# создайте программу для комп клуба, которая будет спрашивать играл ли этот человек в нашу игру, если "нет" не играл, тогда регистрируемся, он создаёт себе логин и пароль, и этот логин и пароль мы записываем к себе в список, а если он скажет, что у вас играл, мы должны проверить свой список клиентов, если он там есть, скажем "Добро пожаловать в борцовский клуб", а если нет в списке, отправляем его на регистрацию. 
# Дальше после входа, он должен пополнить свой баланс или проверить  сколько у него на балансе денег. 
# У нашего комп клуба есть тарифы, и может выбрать из этих тарифов, если хватает денег и он выбирает, то с его баланса снимается эта сумма.
tarif = {
    '3 часа': 150,
    '5 часов': 200,
    '7 часов': 330}
clients = {
    "Agent007": {'password':'qwerty', 'balance':300},
}
def register():
    login = input("Введите логин: ")
    password = input("Введите пароль: ")
    password2 = input("Введите пароль: ")
    if len(password) == len(password2):
        clients[login]={'password': password, 'balance': 0}
        print(f"Добро пожаловать в борцовский клуб")
    else:
        print("Разные пароли")

def login():
    login = input("Введите логин: ")
    if login in clients:
        password = input("Введите пароль: ")
        if password == clients[login]['password']:
                print("Снова добро пожаловать в борцовский клуб")
        else:
                print("пароль не совпадает")
    else:
        print("Нет такого юзера")

def show_balance(login):
    print("Ваш счёт:", clients[login]['balance'],"сом")

def choose_tarif(login):
    for choice, price in tarif.items():
        print(f"{choice} - {price} сом")
    choice = input("Выберите тариф: ")
    if choice in tarif:
        price = tarif[choice]
        if clients[login]['balance'] >= price:
            clients[login]['balance'] -= price
            print(f"Вы выбрали тариф '{choice}'. С вашего баланса списано {price} сом")
            print(f"Остаток: {clients[login]['balance']} сом")
        else:
            print("Такого тарифа нет")


