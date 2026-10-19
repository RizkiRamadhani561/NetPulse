with open('app/main.py') as f:
    lines = f.readlines()
    for i in range(169, min(210, len(lines))):
        print(f'{i+1}: {lines[i]}', end='')
