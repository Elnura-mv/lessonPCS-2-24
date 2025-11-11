class BankAccount:
    def __init__(self, owner, pin_code):
        self.__owner = owner
        self.__pin_code = pin_code
        self.__balance = 0

    def get_balance(self, pin):
        if pin == self.__pin_code:
            return f"Баланс: {self.__balance} сом"
        else:
            return "Неверный пин-код"

    def deposit(self, dengi):
        if dengi > 0:
            self.__balance += dengi
            print(f"Счёт пополнен на {dengi} сом.")
        else:
            print("Сумма должна быть положительной.")

    def withdraw(self, dengi, pin):
        if pin != self.__pin_code:
            print("Неверный пин-код")
            return
        if dengi > self.__balance:
            print("Недостаточно средств")
        elif dengi <= 0:
            print("Сумма должна быть больше нуля")
        else:
            self.__balance -= dengi
            print(f"Снято {dengi} сом. Остаток: {self.__balance} сом")

    def change_pin(self, old_pin, new_pin):
        if old_pin == self.__pin_code:
            self.__pin_code = new_pin
            print("пин-код успешно изменён.")
        else:
            print("Неверный старый пин-код")

    def info(self):
        print(f"Владелец: {self.__owner}")
        print("Баланс: **** сом")


acc = BankAccount("Айжан", 1234)
acc.deposit(1000)
print(acc.get_balance(1234))   
acc.withdraw(300, 1234)        
acc.info()                     
acc.change_pin(1234, 9999)
print(acc.get_balance(9999))   
