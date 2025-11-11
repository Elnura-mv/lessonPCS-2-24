#Наследование
#Инкапсуляция
#       public-публичный
# _protected-зашишёный
# __private-приватный
# Полиформизим
class Animal:#родительский класс
    def __init__(self, name, age , color): #конструктор класса 
        self.name = name #атрибут класса 
        self.age = age
        self.__color = color
    def info(self):
        print(f"имя:{self.name} Возрост:{self.age}цвет:{self.color}")

class Cat(Animal):#дочерный класс
    def mau(self):
        print("мия")






class Book:
   def __init__(self,title,author,year):
      self.title = title
      self.author = title
      self.year = year
      self.is_available = True
  
   def info(self):
      print(f"""Называние:{self.title}, Автор:{self.author})
             Год: {self.year}   
             в наличии {'есть'if self.is_available== True else'нету'}""')
   def borrow(self):
       if self.is_available:
            self.is_avaliable = Fal