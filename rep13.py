a = -2
b = 5
if a > b:
    print(a)
elif b > a:
    print(b)

############
x = -7
if x > 0:
    print("положительное")
elif x < 0:
    print("отрицательное")

############

a = -5
if a > 0:
    print(a)
elif a < 0:
    print(a*-1)

##############

# num_1 = int(input("Введите число: "))
# num_2 = int(input("Введите число: "))
# if num_1 == num_2:
#     print("Yes")
# else:
#     print("No")
##############

n = 78
if n > 100 or n < -100:
    print("-")
else:
    print("+")

###############

# month = int(input("Введите номер месяца: "))
# if month < 1 and month > 12:
#     print("Введите номер месяца корректно")
# elif month == 1 or month == 2 or month == 12:
#     print("Зима") 
# elif month == 3 or month == 3 or month == 4:
#     print("Весна")
# elif month == 6 or month == 7 or month == 8:
#     print("Лето")
# elif month == 9 or month == 10 or month == 11:
#     print("Осень")

#############

# num_1 = input("Введите число: ")
# num_2 = input("Введите число: ")
# num_3 = input("Введите число: ")
# if num_1 > 10 and num_2 > 10 and num_3 > 10:
#     print("Yes")
# else:
#     print("No")

#############

a = 345
b = -354
c = 32
positive = 0
if a > 0:
    positive += 1
if b > 0:
    positive += 1
if c > 0:
    positive += 1
print(positive)

##################

# years = int(input("Введите количество лет: "))
# months = int(input("Введите количество месяцев: "))
# allMonths = years * 12 + months
# days = allMonths * 29
# print(days)

#######################

first_num = int(input("Введите число: "))
if first_num % 3==0 and first_num % 5==0:
    print("ого, делится")
elif first_num % 3==0:
    print("арара")
elif first_num % 5==0:
    print("огого")












    



