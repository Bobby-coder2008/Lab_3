import re
import csv

with open('lab_works/lab_5/task1-ru.txt', 'r', encoding='utf-8') as f:
    file_ru = f.read()

with open('lab_works/lab_5/task1-en.txt', 'r', encoding='utf-8') as f:
    file_en = f.read()

with open('lab_works/lab_5/task2.html', 'r', encoding='utf-8') as f:
    file_html = f.read()

with open('lab_works/lab_5/task3.txt', 'r', encoding='utf-8') as f:
    file_task = f.read().split(' ')  


counter=0
row = ' '
file_task_3 = []
for i in file_task:
    counter+=1
    row += i+' '
    if counter == 5:
        file_task_3.append(row)
        row = ' '
        counter = 0
print(file_task_3)




def comb(text):
    pattern = r'\b(?=[A-Za-zА-Яа-яЁё\d]*[A-Za-zА-Яа-яЁё])(?=[A-Za-zА-Яа-яЁё\d]*\d)[A-Za-zА-Яа-яЁё\d]+\b'
    return re.findall(pattern, text)

9
def digit(text):
    pattern = r'\b(?:[0-9]|-(?:[1-9]\d*))\b'
    return re.findall(pattern, text)


def image_links(text): 
    pattern = r'https?://[^\s"]+\.(?:jpg|jpeg|png|gif|bmp|svg|webp)' 
    return re.findall(pattern, text, flags=re.IGNORECASE)


def db(lines):
    rows = []
    re_id = r' ([0-9]{1,3}) ' 
    re_email = r' [A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,} ' 
    re_date = r' \d{4}-\d{2}-\d{2} ' 
    re_site = r' https?://[^\s]+ ' 
    re_surname = r' [A-Z][a-z]+(?:-[A-Z][a-z]+)? '

    for line in lines:  
        id_ = re.findall(re_id, line) 
        surname = re.findall(re_surname, line) 
        email = re.findall(re_email, line) 
        date = re.findall(re_date, line) 
        site = re.findall(re_site, line) 
        rows.append([ 
            id_[0] if id_ else "", 
            surname[0] if surname else "", 
            email[0] if email else "", 
            date[0] if date else "", 
            site[0] if site else "" ])
    
    with open("result.csv", "w", encoding="utf-8", newline="") as csv_table:
        writer = csv.writer(csv_table, delimiter=";") 
        writer.writerow(["ID", "Фамилия", "Email", "Дата регистрации", "Сайт"]) 
        writer.writerows(rows)


print('Числа меньше 10:')
print(digit(file_en), digit(file_ru))
print('Сочетания:')
print(comb(file_en), comb(file_ru))
print('Ссылки на изображения:')
print(image_links(file_html))
db(file_task_3)
print('База пользователей сгенерирована')
