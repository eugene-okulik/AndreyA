a = 'результат работы программы: 209'
b = 'результат операции: 42'
c = 'результат операции: 54'
d = 'результат работы программы: 209'
e = 'результат: 2'


def parse_and_increment(result_opr):
    get_number = int(result_opr.split()[-1])
    print(get_number + 10)


parse_and_increment(e)
