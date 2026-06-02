from csv import reader
import pandas as pd


print('\n')
print('количество записей, у которых в поле Название строка длиннее 30 символов:')

with open('lab_works/lab_2/books.csv', encoding = 'windows-1251') as csvfile:
    table = reader(csvfile,delimiter=';')
    counter_row = 0
    for row in table:
        if len(row[1])>30:
            counter_row+=1
    print(counter_row)
print('\n')



print('поиск по автору')
def search(table, search_line):
    flag = 0
    for row in table:
        if string_find(row[3], search_line) != -1 and float(row[7])>150:
            flag+=1
            print(row[1])  
                
    if flag == 0:
        print('ничего не найдено')
    else:
        print(f'найдено элементов: {flag}')


def string_find(string, search_line):
    lower_case = string.lower()
    return lower_case.find(search_line.lower()) 




while True:
    search_line = input('Введите запрос:')
    if search_line in ['0','']:
        break

    try:
        with open('lab_works/lab_2/books.csv', encoding='windows-1251') as csvfile:
            table = reader(csvfile, delimiter=';')
            search(table, search_line)
    except FileNotFoundError:
        print('Файл не найден')



print('\n')
#генератор библиографических ссылок

from random import sample

def search(table, search_line):
    output = open('result.txt','w', encoding = 'windows-1251')
    random_elements = sample([row for row in table], 20)
    for row in random_elements:
        output.write(f'<{row[3]}>.<{row[1]}> - {row[6][6:10]}\n')  
                
    output.close()



with open('lab_works/lab_2/books.csv', encoding='windows-1251') as csvfile:
    table = reader(csvfile, delimiter=';')
    search(table, search_line)

print('\n')

#Средний показатель Value


from xml.dom import minidom
from decimal import Decimal


doc = minidom.parse('lab_works/lab_2/currency (1).xml')          
valutes = doc.getElementsByTagName('Valute')

values = []

for valute in valutes:
    value_node = valute.getElementsByTagName('Value')[0]
    value_text = value_node.firstChild.data              
    value_decimal = Decimal(value_text.replace(',', '.'))
    values.append(value_decimal)


if values:  
    average_value = sum(values) / len(values)
else:
    average_value = Decimal('0')

print(f"Всего валют в файле: {len(values)}")
print(f"Средний показатель Value = {average_value:.4f}")
