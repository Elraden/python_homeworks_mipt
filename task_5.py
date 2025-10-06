s = input()

try:
    num = float(s)
    print(num)
except ValueError:
    print(f"Строку {s} невозможно преобразовать к числу с плавающей точкой")
