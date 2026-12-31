import csv
import re

# 1
with open('task1-ru.txt') as file:
    text1 = file.read()

figs = re.findall(r'\bрис. \d+\b', text1)
print('figs:', figs)
words = re.findall(r'\b[а-яё]{4}\b', text1, re.I)
print('words:', words)
print()
print()

# 2
with open('task2.html') as file:
    text2 = file.read()

fronts_styles = re.findall(r"(?<=font-style: )\w+(?=;)", text2)
fronts_sizes = re.findall(r"(?<=font-size: )\d+(?=;)", text2)

print('fronts_styles:', fronts_styles)
print('fronts_sizes:', fronts_sizes)
print()
print()

# 3
with open('task3.txt') as file:
    text3 = file.read()
ids = re.findall(r"(?<=\s)\d+(?=\s)", text3)
second_names = re.findall(r"(?<=\s)[a-zA-Z]+(?=\s)", text3)
emails = re.findall(r"\b[a-zA-Z0-9._%+-]+@[a-zA-Z0-9._%+-]+\.[a-zA-Z]{2,}\b", text3)
date = re.findall(r"(?<=\s)\d{4}-\d{2}-\d{2}(?=\s)", text3)
sites = re.findall(r"\bhttps?://(?=www\.)?[a-zA-Z0-9._%+-]+\.[a-zA-Z]{2,}\b", text3)


rows = [('ID', 'Фамилия', 'Електронная почта', 'Дата', 'Сайт')] + list(zip(ids, second_names, emails, date, sites))

with open('resultLab5Task3.csv', 'w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file, delimiter=';')
    writer.writerows(rows)

# 4
with open('task_add.txt') as file:
    text4 = file.read()

files_names = re.findall(r"\b[a-zA-Z0-9_%+)( -]+\.[0-9]*[a-zA-Z]+[0-9]*[a-zA-Z]*\b", text4)

phones = re.findall(r'(?:\+\d{1,3}[\s().-]*\d{2,4}[\s().-]*\d{2,4}[\s.-]*\d{2,4}|\(?\d{2,4}\)?[- ]\d{2,4}[- ]\d{2,4}[- ]\d{2,4})', text4)

date = re.findall(
    r"\d{4}[-./](?:1[0-2]|0[1-9])[-./](?:0[1-9]|[12][0-9]|3[01])|"
    r"\d{4}[-./](?:0[1-9]|[12][0-9]|3[01])[-./](?:1[0-2]|0[1-9])|"
    r"(?:0[1-9]|[12][0-9]|3[01])[-./](?:1[0-2]|0[1-9])[-./]\d{4}|"
    r"(?:1[0-2]|0[1-9])[-./](?:0[1-9]|[12][0-9]|3[01])[-./]\d{4}",
    text4
)

print('files_names:', files_names)
print('phones:', phones)
print('date:', date)
