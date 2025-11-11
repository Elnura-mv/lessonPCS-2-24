# name = input("Введите имя: ").title()
# print(f'Привет, {name} !')
# ##############

# age = int(input("Введите возраст: "))
# next_year = age + 1
# print(next_year)
# #############

# a = input("Длина: ")
# b = input("Ширина: ")
# print(a * b)
###################

# a = 'прппиро'
# b = True
# c = 45657
# print(type(a))
# print(type(b))
# print(type(c))
####################

# sen = input("Введите предложение: ")
# probel = sen.count(' ')
# print(len(sen)-probel)
# ####################

# sen = input("Введите предложение: ")
# a = ("Python")
# if a in sen:
#     print("Да, это про Python")
# else:
#     print("Нет, не про Python") 
#######################

# name_surname = input("Введите ФИ: ").title()
# print(name_surname)
# ###################

sent = input("Введите предложение: ")
count = 0
vowels = ('а, е, ё, и, о, у, ы, э, ю, я')
for sent in vowels:
    if vowels in sent:
        count += 1
print(count)
###################

# a = int(input("Введите число: "))
# if a > 0:
#     print("+")
# elif a < 0:
#     print("-")
# else:
#     print("0")
#######################

mark = int(input("Введите оценку: "))
if mark == 5:
    print("Отлично")
elif mark == 4:
    print("Хорошо")
elif mark == 3:
    print("Удовлетворительно")
else:
    print("Плохо")
####################


