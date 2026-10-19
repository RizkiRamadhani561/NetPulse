import codecs

# Read UTF-16 encoded file
with open('src/app/globals.css', 'rb') as f:
    raw = f.read()

# Decode from UTF-16 LE
content = raw.decode('utf-16-le', errors='ignore').lstrip('\ufeff')

# Write as UTF-8
with open('src/app/globals.css', 'w', encoding='utf-8') as f:
    f.write(content)

print('[OK] CSS encoding fixed')
