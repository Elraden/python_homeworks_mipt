total_sum = 0

try: 
    with open('prices.txt', 'r', encoding='utf-8') as p:
        for line in p:
            name, count, price = line.strip().split('\t')
            total_sum += int(count) * int(price)
except FileNotFoundError:
    print('Файл prices.txt не найден')   
else: 
    print(f'Общая стоимость заказа: {total_sum}')