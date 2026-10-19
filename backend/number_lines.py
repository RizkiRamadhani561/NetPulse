with open('app/main.py', 'r') as src:
    lines = src.readlines()

with open('main_numbered.txt', 'w') as dst:
    for i, line in enumerate(lines[160:220], 161):
        dst.write(f'{i:3d}|{line}')

print('Created main_numbered.txt')
