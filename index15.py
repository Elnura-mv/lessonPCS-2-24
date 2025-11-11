# Инкапсуляция - скрытие и защита
    # public - публичный
    # _protected - защищенный
    # __private - приватный
# Наследование
class Animal: # Родительский класс
    def __init__(self, name, age, color, gender):
        self.name = name # атрибуты класса
        self.__age = age # атрибуты класса
        self.color = color # атрибуты класса
        self.gender = gender # атрибуты класса

    # декораторы
    @property
    def age(self):
        return self.__age
    
    @age.setter
    def age(self, newage):
        if newage > 0 and newage < 20:
            self.__age = newage

    def set_name(self, new_name): # методы класса
        self.name = new_name

    def info(self): # методы класса
        print(f"{self.name} Возраст: {self.age} Цвет: {self.color} Пол: {self.gender}")

class Cat(Animal): # Дочерние классы / наследуются от родителя
    def meow(Animal):
        print("мяу-мяу")

class Dog(Animal):
    def gav(self):
        print("gav-gav")

cat1=Cat('Felix', 2, 'черный', 'самец')
dog1=Dog('Bobik', 3, 'серая', 'самец')
cat1.meow()
dog1.gav()



class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def buy(self, amount):
        if amount > self.quantity:
            print(f"Недостаточно товара на складе {self.name}")
            return
        self.quantity -= amount
        print("Покупка {amount} {self.name}")

    def show_info(self):
        print(f"Название {self.name} Цена:{self.price} Кол-во:{self.quantity}")

class FoodProduct(Product):
    def __init__(self, name, price, quantity, expiration_date):
        super().__init__(self, name, price, quantity)
        self.expiration_date = expiration_date

    def show_expiration(self):
        print(f"Товар: {self.name}, срок гарантии {self.expiration_date}")


class ElectronicsProduct(Product):
    def __init__(self, name, price, quantity, warranty_years):
        super().__init__(self, name, price, quantity)
        self.warranty_years = warranty_years

    def show_warranty(self):
        print(f"Товар: {self.name}, срок гарантии {self.warranty_years}")

bread = FoodProduct('Хлеб', 25, 10, "25.11.2025")
laptop = ElectronicsProduct('Ноутбук acer', 55000, 4, "1")
bread.show_info()
laptop.show_info()
bread.show_expiration()
laptop.show_warranty()
bread.buy(3)
laptop.buy(1)
bread.show_info()




    
    
        