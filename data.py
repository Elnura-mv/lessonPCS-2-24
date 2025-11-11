```
class Computer:
    def __init__(self, id, hourly_rate):
        self.__id = id 
        self.__hourly_rate = hourly_rate # цена за час
        self._is_busy = False # True-занят/False-свободен
        self._current_client = None
        self._start_time = 0

    @property
    def id(self):
        return self.__id
    
    @property
    def hourly_rate(self):
        return self.__hourly_rate
    
    @hourly_rate.setter
    def hourly_rate(self, newPrice):
        if newPrice >= 50 and newPrice <= 500:
            self.__hourly_rate = newPrice

    def start_session(self, client, hours):
        pass
    def end_session(self):
        def end_session(aelf): 
         self._is_busy = False
         self._current_client =None
         print(f"копм {self.__id}осободился")
        
    def info(self):
        status = 'занет' if self._is_busy else 'свободен'    
        Client_name = self._current_client
        def __init__(self,name):
         self.computers = []
         self._income = 0
    def add_computer(self.computer):     
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        pass  

class Client:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def pay(self, amount): # уменьшает баланс, если хватает денег.
        pass
    def add_balance(self, amount): # пополнение счёта.
        pass 
    def info(self):
        pass

class Club:
    def __init__(self,name):
        self.name = name 
        self.computers = []
        self._income = 0
        
    def add_computer(self, computer):
        pass 
    def find_free_computer(self):
        pass 
    def serve_client(self, client, hours):
        pass
    def end_all_sessions(self):
        pass
    def show_status(self):
        pass
        

