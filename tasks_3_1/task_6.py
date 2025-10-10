num = int(input())

try:
    import math
    res = math.sqrt(num)
    print(f"Квадратный корень числа {num} равен {res}")
except ImportError:
    print("Невозможно импортировать модуль")
except ValueError:
    print(f"Невозможно использовать модуль sqrt для отрицательного числа = {num}")
