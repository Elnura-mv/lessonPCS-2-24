some_string =  "Adverts"
print (some_string[2:5])


ai = "Aidana"
ad = "Adilet" 
print(ai[0], ad[0], ai[1], ad[1], ai[2], ad[2], ai[3], ad[3], ai[4], ad[4], ai[5], ad[5])


# Вам даётся текст:
text = 'Advertising companies say advertising is necessary and important. It informs people about new products. Advertising hoardings in the street make our environment colorful. And adverts on TV are often funny. Sometimes they are mini-dramas and we wait for the next programme in the mini-drama.' 











movies = ["Люси", "Аватар", "Титаник", "Матрица", "Гладиатор"]
print("Введите название фильма:", movies)
request = int(input("Нажмите на 1 - если хотите добавить фильм \nНажмите на 2 - если хотите найти фильм \nНажмите на 3 - если хотите удалить фильм \nНажмите на 4 - если хотите изменить фильм \nВведите выбор:"))
if request == 1:
    new_movie = input('Введите фильм для добавления: ').title
    movies.append(new_movie)
    print(movies)
elif request == 2:
    movie = input('Введите имя для нахождения фильма: ').title
    if movie in movies:
        print(movie)
    else:
        print("Нет такого фильма")
elif request == 3:
    movie = input('Введите имя для удаления: ').title
    if movie in movies:
        movies.remove(movie)
        print(movies)
    else:
        print("Нет такого имени")
elif request == 4: 
     movie = input('Введите фильм для изменения: ').title
     if movie in movies:
         rename = input("Напишите новое имя").title
         movies.remove(movie)
         movies.append(rename)
         print(movies)
     else:
         print("Нет такого имени")