import os
import sys

def fix_file_encoding(filepath):
    """Fix UTF-16 encoded files to UTF-8."""
    try:
        with open(filepath, 'rb') as f:
            raw = f.read()
        
        # Try UTF-16 LE first (most common)
        try:
            content = raw.decode('utf-16-le', errors='ignore').lstrip('\ufeff')
        except:
            # Fallback to UTF-8
            content = raw.decode('utf-8', errors='ignore')
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        
        return True
    except Exception as e:
        print(f"Error fixing {filepath}: {e}")
        return False

# Scan and fix all tsx/ts/css files
root = 'src'
fixed = 0
for dirpath, dirnames, filenames in os.walk(root):
    for fname in filenames:
        if fname.endswith(('.tsx', '.ts', '.css', '.json')):
            fpath = os.path.join(dirpath, fname)
            if fix_file_encoding(fpath):
                print(f"[OK] {fpath}")
                fixed += 1

print(f"\n[OK] Fixed {fixed} files")
