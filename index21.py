class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
   
    def info(self):
        print(f"Имя: {self.name}, Возраст: {self.age}")


class Employee(Person):
    def __init__(self, name, age, salary, position):
        super().__init__(name, age)
        self.salary = salary
        self.position = position
   
    def calculate_salary(self):
        return self.salary

    def info(self):
        super().info()
        print(f"Должность: {self.position}, Зарплата: {self.salary}")


class Chef(Employee):
    def __init__(self, name, age, salary):
        super().__init__(name, age, salary, "Повар")

    def cook(self, dish_name):
        print(f"Повар {self.name} готовит {dish_name}")


class Waiter(Employee):
    def __init__(self, name, age, salary):
        super().__init__(name, age, salary, "Официант")

    def take_order(self, dish_list):
        print(f"Официант {self.name} принимает заказ: {[d.name for d in dish_list]}")
        return Order(dish_list)


class Manager(Employee):
    def __init__(self, name, age, salary):
        super().__init__(name, age, salary, "Менеджер")

    def calculate_profit(self, income, expenses):
        return income - expenses

class Dish:
    def __init__(self, name, price, ingredients):
        self.name = name
        self.price = price
        self.ingredients = ingredients

    def __str__(self):
        return f"Блюдо: {self.name}, Цена: {self.price} руб., Ингредиенты: {', '.join(self.ingredients)}"

class Menu:
    def __init__(self):
        self.dishes = []

    def add_dish(self, dish):
        self.dishes.append(dish)

    def remove_dish(self, name):
        self.dishes = [d for d in self.dishes if d.name != name]

    def find_dish(self, name):
        for dish in self.dishes:
            if dish.name == name:
                return dish
        return None

    def show_menu(self):
        print("Меню ресторана:")
        for dish in self.dishes:
            print(f" - {dish}")

class Order:
    def __init__(self, dishes=None):
        self.dishes = dishes if dishes else []
        self.total = 0
        self.is_paid = False

    def add_dish(self, dish):
        self.dishes.append(dish)

    def calculate_total(self):
        self.total = sum(dish.price for dish in self.dishes)
        return self.total

    def pay(self):
        self.total = self.calculate_total()
        self.is_paid = True
        print(f"Чек: {self.total} руб. Оплата прошла успешно!")


class Restaurant:
    def __init__(self, name):
        self.name = name
        self.menu = Menu()
        self.employees = []
        self.orders = []

    def add_employee(self, employee):
        self.employees.append(employee)

    def add_order(self, order):
        self.orders.append(order)

    def show_employees(self):
        print("Сотрудники ресторана:")
        for e in self.employees:
            e.info()
            print("—" * 40)

    def show_orders(self):
        print("Список заказов:")
        for i, o in enumerate(self.orders, 1):
            status = "Оплачен" if o.is_paid else "Не оплачен"
            print(f"Заказ {i}: {[d.name for d in o.dishes]} — {status}, сумма: {o.calculate_total()} руб.")

    def total_income(self):
        return sum(o.total for o in self.orders if o.is_paid)

if __name__ == "__main__":
    restaurant = Restaurant("Gourmet Palace")

    pasta = Dish("Паста", 350, ["макароны", "сыр", "сливки"])
    soup = Dish("Суп", 250, ["овощи", "бульон"])
    steak = Dish("Стейк", 700, ["говядина", "специи"])

    restaurant.menu.add_dish(pasta)
    restaurant.menu.add_dish(soup)
    restaurant.menu.add_dish(steak)

    restaurant.menu.show_menu()
    chef = Chef("Иван", 35, 50000)
    waiter = Waiter("Олег", 25, 30000)
    manager = Manager("Анна", 40, 60000)

    restaurant.add_employee(chef)
    restaurant.add_employee(waiter)
    restaurant.add_employee(manager)

    restaurant.show_employees()

    order = waiter.take_order([pasta, steak])
    restaurant.add_order(order)
    order.pay()

    print(f"Общая прибыль: {restaurant.total_income()} руб.")
