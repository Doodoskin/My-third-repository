def calculate():
    x = float(input("Введите первое число: "))
    operator = input("Введите оператор (+, -, *, /): ")
    y = float(input("Введите второе число: "))

    if operator == '+':
        result = x + y
    elif operator == '-':
        result = x - y
    elif operator == '*':
        result = x * y
    elif operator == '/':
        if y != 0:
            result = x / y
        else:
            return "Ошибка: деление на ноль"
    else:
        return "Ошибка: неверный оператор"

    return result

print(calculate())