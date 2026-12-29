PRICE_LIST = '''тетрадь 50р
книга 200р
ручка 100р
карандаш 70р
альбом 120р
пенал 300р
рюкзак 500р'''


# item.split()[0] - ключ словаря
# int(item.split()[1].replace('р', '')) - значение словаря
# for item in - цикл перебора
# PRICE_LIST.split('\n') - источник: список строк

price_dict = {
    item.split()[0]: int(item.split()[1].replace('р', ''))
    for item in PRICE_LIST.split('\n')
}

print(price_dict)
