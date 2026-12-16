my_dict = {'tuple': (2, 6, 'text', False, 5.17),
           'list': [3, 7, 'text', True, 2.42],
           'dict': {'one': 'value', 'two': 'value2', 'three': 'value3', 'four': 'value4', 'five': 'value5'},
           'set': {1, 3, 'text', False, 7.11}}

# выведите на экран последний элемент
my_tuple = my_dict['tuple']
print(my_tuple[-1])

my_list = my_dict['list']
# добавьте в конец списка еще один элемент
my_list.append('Гоша')
# удалите второй элемент списка
my_list.pop(1)

new_dict = my_dict['dict']
# добавьте элемент с ключом ('i am a tuple',) и любым значением
new_dict['i am a tuple',] = True
# удалите какой-нибудь элемент
del new_dict['two']

my_set = my_dict['set']
# добавьте новый элемент в множество
my_set.add(77)
# удалите элемент из множества
my_set.remove(False)

# В конце выведите на экран весь словарь
print(my_dict)
