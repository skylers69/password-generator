#!/usr/bin/python3    
def gen_eight_char():
    while True:
        print()
        for _ in range(8):
            import string
            import random
            characters = string.ascii_letters
            password_a = "".join(random.choice(characters)
                               for x in range(random.randint(6, 6)))
            password_b = "".join(random.choice(characters)
                               for x in range(random.randint(8, 8)))
            password_c = "".join(random.choice(characters)
                               for x in range(random.randint(10, 10)))
            print (password_a, password_b, password_c, sep='\t')
        print()
        a = input("Press Enter to rerun or type \"q\" to exit: ")
        if a == "q":
            break
def gen_eight_char_num():
    while True:
        print()
        for _ in range(8):
            import string
            import random
            characters = string.ascii_letters + string.digits
            password_a = "".join(random.choice(characters)
                               for x in range(random.randint(6, 6)))
            password_b = "".join(random.choice(characters)
                               for x in range(random.randint(8, 8)))
            password_c = "".join(random.choice(characters)
                               for x in range(random.randint(10, 10)))
            print (password_a, password_b, password_c, sep='\t')
        print()
        a = input("Press Enter to rerun or type \"q\" to exit: ")
        if a == "q":
            break
def gen_eight_char_num_punct():
    while True:
        print()
        for _ in range(8):
            import string
            import random
            characters = string.ascii_letters + string.digits + string.punctuation
            password_a = "".join(random.choice(characters)
                               for x in range(random.randint(6, 6)))
            password_b = "".join(random.choice(characters)
                               for x in range(random.randint(8, 8)))
            password_c = "".join(random.choice(characters)
                               for x in range(random.randint(10, 10)))
            print (password_a, password_b, password_c, sep='\t')
        print()
        a = input("Press Enter to rerun or type \"q\" to exit: ")
        if a == "q":
            break
while True:
    print('''Меню:
          1. Пароль 6, 8, 10 символов, буквы верхнего и нижнего регистра
          2. Пароль 6, 8, 10 символов, буквы верхнего и нижнего регистра + цифры
          3. Пароль 6, 8, 10 символов, буквы верхнего и нижнего регистра + цифры + спец. символы
          4. Выход
    ''')

    choice = input('Ваш выбор: ')
    if choice == "1":
        gen_eight_char()
    elif choice == "2":
        gen_eight_char_num()
    elif choice == "3":
        gen_eight_char_num_punct()
    elif choice == "4":
        print('Завершение.')
        break
    else:
        print()
        print('Некорректный выбор')

