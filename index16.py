# Задача: Система авиабронирования
# Создай программу, используя классы, инкапсуляцию и взаимодействие объектов.
# Программа должна позволять: добавлять и удалять рейсы, покупать и отменять билеты, изменять параметры рейса, рассчитывать общую выручку, показывать статистику.
# Класс Flight: Отвечает за конкретный рейс. Содержит: направление (route), количество мест эконом и бизнес, цены, количество проданных билетов, методы для продажи, отмены и изменения данных.
# Класс Airline: Управляет всеми рейсами: список (или словарь) всех рейсов, методыдобавления, удаления, поиска и статистики.
# Класс Client: Сохраняет данные клиента и купленного билета.



class Flight:
    def __init__(self, route, econom, business, econom_price, business_price):
        self.route = route
        self.econom = econom
        self.business = business
        self.econom_price = econom_price
        self.business_price = business_price
        self.sold = 0

    def show_info(self):
        print(f"{self.route} | Эконом: {self.econom} | Бизнес: {self.business} |"
              f"Цена: {self.econom_price} / {self.business_price} | Продано: {self.sold}")
        
    def buy_ticket(self, ticket_type):
        if ticket_type == "econom" and self.econom > 0:
            self.econom -= 1
            self.sold += 1
            return self. econom_price
        elif ticket_type == "business" and self.business > 0:
            self.business -= 1
            self.sold += 1
            # скидка 10%, если уже продано более 2 билетов
            if self.sold > 2:
                return int(self.business_price * 0.9)
            return self.business_price
        else: 
            print("Нет мест в этом классе.")
            return 0
        
    def cancel_ticket(self, ticket_type):
        if ticket_type == "econom":
            self.econom += 1
        elif ticket_type == "business":
            self.business += 1
        if self.sold > 0:
            self.sold -= 1

    def update(self, econom=None, business=None, econom_price=None, business_price=None):
        if econom is not None: self.econom = econom
        if business is not None: self.business = business
        if econom_price is not None: self.econom_price = econom_price
        if business_price is not None: self.business_price = business_price

class Client:
    def __init__(self, name, flight, ticket_type, price):
        self.name = name
        self.flight = flight
        self.ticket_type = ticket_type
        self.price = price

    def __str__(self):
        return f"{self.name}: {self.flight.route} ({self.ticket_type}) - {self.price} сом"
    
class Airline:
    def __init__(self, name):
        self.name = name
        self.flights = {}
        self.clients = {}
        self.income = 0

    def add_flight(self, flight):
        if flight.route in self.flights:
            print("Такой рейс уже есть.")
        else:
            self.flights[flight.route] = flight
            print(f"Рейс '{flight.route}' добавлен.")

    def remove_flight(self, route):
        if route in self.flights:
            del self.flights[route]
            print(F"Рейс '{route}' удалён.")
        else:
            print("Такого рейса нет")
    
    def buy_ticket(self, name, route, ticket_type):
        
        

        






        