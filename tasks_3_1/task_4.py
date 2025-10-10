index = int(input())
products = ['чай','кофе','молоко','cыр']

try:
    print(products[index])
except IndexError:
    print(f"Индекс {index} выходит за границы списка")