# listPass = {'Gena': 'qwerty'}
# login = input("Введите логин: ")
# n = 1
# if login in listPass:
#     while n < 4:
#         password = input("Введите пароль: ")
#         if password == listPass[login]:
#             print("Успешно")
#         else: 
#             print(f"Неправильный пароль, попыток {n} из 3х")
#             n += 1
#     print("Заходить через 5 минут")
# else: 
#     print("Not user")

class Transport:
    def __init__(self, speed, capacity):
        self._speed = speed # текущая скорость
        self._capacity = capacity # вместимость (кол-во пассажиров)

    def start(self): # сообщение, что транспорт начал движение
        print("Транспорт начал движение")
    def stop(self): # сообщение, что транспорт остановился
        print("Транспорт остановил движение")
    def info(self): # строка с основной инфо о транспорте
        print(f"Скорость {self._speed} км/ч, вместимость {self._capacity} человек")


class Car(Transport):
    def __init__(self, speed, capacity, brand):
        super().__init__(speed, capacity)
        self.brand = brand # марка автомобиля

    def info(self):
        base_info = super().info()
        print(f"Автомобиль {self.brand}: {base_info}")
    

class Bus(Transport):
    def __init__ (self, speed, capacity, route_number):
        super().__init__(speed, capacity)
        self.route_number = route_number # номер маршрута

    def info(self):
        base_info = super().info()
        print(f"Автобус {self.route_number}: {base_info}")


class Electric:
    def __init__(self, battery_level):
        self._battery_level = battery_level

    def charge(self):
        self._battery_level = 100
        print("Батарея заряжена")

    def battery_status(self):
        print(f"Заряд батареи: {self._battery_level}")
        

class ElectricCar(Car, Electric):
    def __init__(self, speed, capacity, brand, battery_level):
        Car.__init__(self, speed, capacity, brand)
        Electric.__init__(self, battery_level)

    def info(self):
        car_info = super().info()
        print(f"Электромобиль {self.brand}: {car_info}, заряд {self._battery_level}%")

tesla = ElectricCar(120, 5, 'Tesla', 85)
tesla.start()
tesla.charge()
print(tesla.info())

bus = Bus(50, 40, 13)
bus.start()
print(bus.info())

class Person:
    def __init__(self, name, age, balance):
        self.name = name
        self.age = age
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        return self.balance

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"Вы сняли {amount} сом, осталось: {self.balance} сом")
            return True
        else: 
            print(f"Недостаточно денег, у вас: {self.balance} сом")
            return False

    def info(self):
        print(f"{self.name} | Возраст: {self.age} | Денег: {self.balance} сом")


class Bank:
    def __init__(self, name):
        self.name = name
        self.clients = []  # список объектов Person
        self.products = [] # (депозиты, кредиты, рассрочки)
        self.income = 0    # доход банка

    def add_client(self, client):
        self.clients.append(client)
        print(f"Клиент {client.name} добавлен")

    def add_product(self, product):
        self.products.append(product)
        print("Продукт добавлен")

    def add_income(self, amount):
        self.income += amount
        
    def calculate_total_profit(self):
        print(f"Доход банка: {self.income} сом")
        return self.income
    
    def show_clients(self):
        print("\nНаши клиенты:")
        for i in self.clients:
            i.info()

    def show_products(self):
        print("\nНаши продукты:")
        for i in self.products:
            i.info()


class BankProduct:
    def __init__(self, client, amount, interest_rate, term_months):
        self.client = client      # клиент
        self.amount = amount      # сумма
        self.interest_rate = interest_rate  # процентная ставка
        self.term_months = term_months      # срок (в месяцах)

    def calculate_interest(self):
        return self.amount * (self.interest_rate / 100) * (self.term_months / 12)
    
    def info(self):
        print(f"{self.client.name} сумма: {self.amount} сом, ставка: {self.interest_rate}%, срок: {self.term_months} мес.")


# --- 4. Класс Deposit ---
class Deposit(BankProduct):
    # Деньги клиента передаются банку, по окончании срока клиент получает сумму + проценты.
    def close_deposit(self, bank):
        if self.client.withdraw(self.amount):
            profit = self.calculate_interest()
            payout = self.amount + profit
            self.client.deposit(payout)
            bank.add_income(profit * 0.1)  # банк забирает себе 10% от процентов
            print(f"Депозит закрыт: клиент {self.client.name} получил {payout} сом (включая {profit} сом процентов)")
        else:
            print(f"{self.client.name} не смог открыть депозит — недостаточно средств.")


# --- 5. Класс Credit ---
class Credit(BankProduct):
    # Банк выдаёт клиенту деньги, которые тот возвращает с процентами
    def monthly_payment(self):
        total = self.amount + self.calculate_interest()
        return total / self.term_months

    def close_credit(self, bank):
        total = self.amount + self.calculate_interest()
        if self.client.balance >= total:
            self.client.withdraw(total)
            bank.add_income(self.calculate_interest())  # проценты — доход банка
            print(f"{self.client.name} закрыл кредит. Выплачено {total} сом (включая {self.calculate_interest()} сом процентов)")
        else:
            print(f"{self.client.name} не хватает средств для закрытия кредита!")


# --- 6. Класс Installment ---
class Installment(BankProduct):
    def __init__(self, client, amount, term_months, product_name, commission_rate):
        super().__init__(client, amount, 0, term_months)
        self.product_name = product_name
        self.commission_rate = commission_rate

    def monthly_payment(self):
        commission = self.amount * (self.commission_rate / 100)
        total = self.amount + commission
        return total / self.term_months

    def close_installment(self, bank):
        commission = self.amount * (self.commission_rate / 100)
        total = self.amount + commission
        if self.client.balance >= total:
            self.client.withdraw(total)
            bank.add_income(commission)
            print(f"{self.client.name} закрыл рассрочку '{self.product_name}', оплачено {total} сом (включая комиссию {commission} сом)")
        else:
            print(f"{self.client.name} не хватает денег для оплаты рассрочки '{self.product_name}'")

    def info(self):
        print(f"Рассрочка: {self.product_name}, Клиент: {self.client.name}, Сумма: {self.amount} сом, Комиссия: {self.commission_rate}%, Срок: {self.term_months} мес.")


# --- Тест ---
if __name__ == "__main__":
    bank = Bank("Бакай Банк")

    p1 = Person("Айбек", 30, 50000)
    p2 = Person("Сауле", 27, 30000)

    bank.add_client(p1)
    bank.add_client(p2)

    dep = Deposit(p1, 20000, 10, 12)
    cred = Credit(p2, 10000, 12, 12)
    inst = Installment(p1, 15000, 10, "Ноутбук", 5)

    bank.add_product(dep)
    bank.add_product(cred)
    bank.add_product(inst)

    dep.close_deposit(bank)
    cred.close_credit(bank)
    inst.close_installment(bank)

    bank.calculate_total_profit()
    bank.show_clients()
    bank.show_products()




         
