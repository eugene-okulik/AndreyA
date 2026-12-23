number = 9

while True:
    user_number = int(input('Guess the number from 1 to 10: '))
    if user_number != number:
        print('попробуйте снова')
    else:
        print('Поздравляю! Вы угадали!')
        break
