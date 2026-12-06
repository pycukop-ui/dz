import random
password = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
def q1():
    player = int(input('Укажите длину пароля! '))
    password1 = ''
    for i in range(player):
        password1 += random.choice(password)
    print('Пароль сгенерирован! ',  password1)
q1()





