# Вариант 2. С полным удалением дублирующихся строк

with open('input.txt', 'r', encoding='utf-8') as f:
    lines = [line.strip() for line in f]
    count_lines = {}
    for line in lines:
        if line in count_lines:
            count_lines[line] += 1
        else:
            count_lines[line] = 1

with open('unique_output2.txt', 'w', encoding='utf-8') as output:
    for line, count in count_lines.items():
        if count == 1:
            output.write(line + '\n')