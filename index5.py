# Функции = это кусочек кода, который мы можем написать один раз и использовать множество раз
# она помогает:
# 1) не повторять один и тот же код
# 2) делает программу аккуратнее и понятнее
# 3) удобно передавать данные внутрь и получать результат

# функция бывает двух видов:
#     1) встроенные функции print(), input(), type(), len(), list(), dict() и т.п.
#     2) пользовательские функции, е функции что мы пишем сами через def, они бывают с аргументами и без аргументов
# def - исп только тогда, когда мы создаём функцию

# функция без аргументов
def HelloPrint():
    return 'Hello world'

print(HelloPrint())

# функция с аргументами
def HelloPrint(name):
    return f'Hello world {name}'

print(HelloPrint("Elnura"))

# Создайте калькулятор используя функцию, цикл, условие, ввод и вывод данных
def calc(num1, symbol, num2):
    while True:
        if symbol == '+':
            return num1+num2
        elif symbol == '-':
            return num1-num2
        elif symbol == '*':
            return num1*num2
        elif symbol == '/':
            return num1/num2
        elif symbol == '**':
            return num1**num2
        elif symbol == '//':
            return num1//num2
        elif symbol == '%':
            return num1%num2
        else:
            print("Пишите только символы")
        
a = int(input("Первое:"))
s = input("Символ + - * / ** // %")
b = int(input("Второое:"))
print(calc(a,s,b))