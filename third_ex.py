# Программа загадывает число от 0 до 1000. Необходимо угадать число за 10 попыток.
#  Программа должна подсказывать «больше» или «меньше» после каждой попытки.
#  Для генерации случайного числа используйте код: from random import randint num = randint(LOWER_LIMIT, UPPER_LIMIT)

from random import randint

LOWER_LIMIT = 0
UPPER_LIMIT = 1000

random_number = randint(LOWER_LIMIT, UPPER_LIMIT)
attemps = -10

def ask_user():
    while True:
        try:
            answ = int(input("Lets guess a random number (0-1000): "))
        except ValueError:
            print("Введите число!!!")
        
        if answ < 0 or answ > 1000:
            print("Введите число с диапазоном от 0 до 1000!!!")
            continue
        else:
            return answ

while attemps < 0:

    answ = ask_user()

    if random_number > answ:
        print("Число больше")

        answ += 1

    elif random_number < answ:
        print("Число меньше")

        answ += 1

    else:
        print("Вы угадали!!!")

        break