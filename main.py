import json
# Открываем файл для чтения ('r')
with open('students.json', 'r', encoding='utf-8') as f:
    # Загружаем данные из файла в переменную
    data = json.load(f)

for n in data:
    print(n["name"], sum(n["grades"]))



        

