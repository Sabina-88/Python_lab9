# Лабораторна робота №9
# Варіант 1
# Заміна цифр у рядку

import re

# Введення тексту
text = input("Введіть рядок: ")

# Пошук цифр
numbers = re.findall(r'\d', text)
print("Знайдені цифри:", numbers)

# Заміна цифр на #
result = re.sub(r'\d', '#', text)

# Виведення результату
print("Результат:", result)