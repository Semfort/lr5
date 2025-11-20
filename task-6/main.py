# Loel вар 2
file = open("text.txt", "r")#открытие первоначального файла
output = open("output.txt", "w+")#создание нового файла
content = file.readlines()#перенос строк в переменную
for i in content:#создание цикла для перебора каждой строчки
    if len(i) > 5:#проверка на количество символов в строчке
        output.write(i)#добавление строчки в новый документ output.txt