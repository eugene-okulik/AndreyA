import sys


sys.set_int_max_str_digits(0)  # позволяет вывести очень большие числа


def fibonacci_generator():
    start_num = (0, 1)  # Создаю кортеж с первыми двумя числами
    a = start_num[0]  # Присваиваю a первое число (0) из кортежа
    b = start_num[1]  # Присваиваю b второе число (1) из кортежа
    while True:  # Цикл бесконечный
        yield a   # yield возвращает текущее значение a
        temp = a  # Сохраняю текущее a во временную переменную
        a = b  # Перемещаю a на позицию b
        b = temp + b  # Новое b это сумма старого a и текущего b


count = 1
for number in fibonacci_generator():
    if count == 5:
        print(number)
    elif count == 200:
        print(number)
    elif count == 1000:
        print(number)
    elif count == 100000:
        print(number)
        break
    count += 1
