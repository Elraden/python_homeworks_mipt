a = int(input())
b = int(input())

try:
    res = a / b
    print("Результат:", res)
except ZeroDivisionError:
    print("На ноль делить нельзя")

