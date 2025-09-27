n = input("Введите 8-разрядное число: ")
if len(n) != 8 or not n.isdigit():
    print("Ошибка: нужно ввести ровно 8 цифр!")
else:
    total = 0
    for digit in n:
        total += int(digit)
        print(f"Сумма цифр числа {n}: {total}")