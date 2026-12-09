# TODO Найдите количество книг, которое можно разместить на дискете
volume = 1.44 #объем дискеты в Мб
pages = 100 #количество страниц в книге
string = 50 #количество строк на странице
char = 25 #количество символов в строке
bites = 4 #количество байтов для кода одного символа

books_bytes = pages*string*char*bites
volume_bytes = volume*1024*1024
count = int(volume_bytes//books_bytes)
print("Количество книг, помещающихся на дискету:", count)
