try:
    with open('text_file.txt', 'r', encoding='utf-8') as f:
        text = f.read()
        for sym in '.,!?:;-—"<>()':
            text = text.replace(sym, ' ')
        words = text.split()
    print(f'Количество слов в файле: {len(words)}')
except FileNotFoundError:
    print('Файл text_file.txt не найден.')