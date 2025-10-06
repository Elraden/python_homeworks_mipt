try:
    a = int(input())
    b = int(input())
    res = a / b
    print("Результат:", res)
except ZeroDivisionError:
    print("На ноль делить нельзя")
except ValueError:
    print("Вводить можно только числа")

