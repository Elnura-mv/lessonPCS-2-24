# *args, **kwargs
# arguments

def add(*args):
    print(args)

add(7,8,5,6,7,89)

a = [5,6,7,8,9]
b = [1,2,*a,3,4]
print(b)


def sum2(*args):
    total = 0
    for n in args:
        total+=n
    print(f"Сумма: {total}")

sum2(4,6,8,30,43,98,)

def printScore(student, *args):
    print(f"Имя: {student}")
    for sc in args:
        print(f"{sc}", end=', ')

printScore("Мао", 2,2,3,4,3,2)

# **kwargs KEYWORD ARGUMENTS - DICT {KEY:VALUE}
def show(**kwargs):
    for k,v in kwargs.items():
        print(f"{k}: {v}")

show(name='Elka', age=18, birth='02.10.2007', city='Irkutsk')


def pets(owner, **kwargs):
    print(f"Хозяин: {owner}")
    for k,v in kwargs.items():
        print(k,v)

pets('Zahid', dog='Bobik', cat='Bruda', eats=['fish', 'meat', 'water'])

# Комбинация
# 1) оператор **kwargs нельзя писать дo *args, если сделаете то будет ошибка
# 2) мы конечно же можем писать не только args и kwargs, но и совсем другими словами, но общепринятые правила говорят чтобы писали именно так *args и **kwargs
def demo(a, *args, **kwargs):
    print('a =',a)
    print('args =',args)
    print('kwargs =',kwargs)

demo('Gena', 3,4,5,6,56,7,8,9, age=45, hobbi='гимнастика', phone='redmi')
my_str ="fhjkjkh455847847" 
import re
numbers = re.findall('{0-9}+',my_str)
nums = []
for i in numbers:







































