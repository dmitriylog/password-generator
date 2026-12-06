import string
import random 
import secrets
uppercase = string.ascii_uppercase
lowercase = string.ascii_lowercase
numbers = string.digits
symbols = string.punctuation

def generate_password(length: int = 8,up: bool = False,low: bool = False,num: bool = False,sym: bool = False):
    if isinstance(length,int) and not isinstance(length,bool):
        if length < 8:
            return 'Неверная длина пароля (должна быть >= 8)'
    else:
        return 'Неверный тип длины пароля (верный - целочисленный (integer))'
    selected = ''
    if up:
        selected += uppercase
    if low:
        selected += lowercase
    if num:
        selected += numbers
    if sym:
        selected += symbols
    if selected == '':
        return 'Не выбраны категории символов для генерации пароля'

    generated_chars = []
    if up:
        generated_chars.append(secrets.choice(uppercase))
    if low:
        generated_chars.append(secrets.choice(lowercase))
    if num:
        generated_chars.append(secrets.choice(numbers))
    if sym:
        generated_chars.append(secrets.choice(symbols))

    while len(generated_chars) < length:
        generated_chars.append(secrets.choice(selected))

    random.shuffle(generated_chars) # перемешивание элементов пароля
    password = "".join(generated_chars) # формирование пароля
    if len(password) == length:
        return password

def question(prompt: str) -> bool: # функция для опроса у пользователя про категории символов 
    while True:
        quest = input(prompt).strip().lower() 
        if  quest == 'y':
            return True
        elif quest == 'n':
            return False
        else:
            print('Некорректный ввод. Только y/n.')

if __name__ == "__main__":
    len_flag = 0
    while len_flag == 0:
        try:
            password_length = int(input('Введите длину пароля (>=8): '))
            if password_length >= 8:
                len_flag = 1
            else:
                print("Неверная длина пароля (нужная длина >=8)")
        except ValueError:
            print("Неверный формат длины (должно быть целое число)")

    enabled_sets = []
    type_flag = 0 # флаг - выбрана ли хотя бы 1 категория типов
    while type_flag == 0:
        if_up = question('Использовать при формировании пароля буквы верхнего регистра? (y/n): ')
        if_low = question('Использовать при формировании пароля буквы нижнего регистра? (y/n): ')
        if_num = question('Использовать при формировании пароля цифры (от 0 до 9)? (y/n): ')
        if_sym = question('Использовать при формировании пароля спец.символы (!"#$ и т.д)? (y/n): ')
            
        if if_low:
            enabled_sets.append('lowercase')
        if if_up:
            enabled_sets.append('uppercase')
        if if_num:
            enabled_sets.append('numbers')
        if if_sym:
            enabled_sets.append('symbols')
    
        if not(if_up or if_low or if_num or if_sym):
            type_flag = 0
            enabled_sets.clear()
            print('\nНеобходимо выбрать хотя бы одну категорию символов.')
        else:
            type_flag = 1

    password = generate_password(password_length,if_up,if_low,if_num,if_sym)
    print(f"\nGenerated password : `{password}`")
    print(f"Length: `{len(password)}`")
    print(f"Enabled sets: {', '.join(enabled_sets)}")