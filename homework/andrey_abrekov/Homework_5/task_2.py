result_opr = 'результат операции: 42'
get_index = (result_opr.index(':'))
last_simbols = result_opr[get_index + 2:]

print(int(last_simbols) + 10)
