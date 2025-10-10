# Вариант 1. С сохранением одного экземпляра дублирующихся строк

try:
    unique_set = set()
    unique_lines = []

    with open('input.txt', 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            if line not in unique_set:
                unique_set.add(line)
                unique_lines.append(line)

    with open('unique_output.txt', 'w', encoding='utf-8') as output:
        for line in unique_lines:
            output.write(line + '\n')
            
except FileNotFoundError:
    print('Файл input.txt не найден')