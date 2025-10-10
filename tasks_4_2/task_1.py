try:
    with open('source.txt', 'r', encoding='utf-8') as s:
        with open('destination.txt', 'w', encoding='utf-8') as d:
            for line in s:
                d.write(line)
except FileNotFoundError:
    print('Файл source.txt не найден')