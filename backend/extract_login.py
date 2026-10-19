#!/usr/bin/env python3
"""Extract login function from main.py to understand its structure."""

with open('app/main.py', 'r') as f:
    lines = f.readlines()

# Find login function
in_login = False
login_lines = []
decorator_count = 0

for i, line in enumerate(lines):
    if '@app.post("/api/v1/auth/login"' in line:
        decorator_count = 2  # decorator + function def
        in_login = True
    
    if in_login:
        login_lines.append((i+1, line))
        if decorator_count > 0 and line.strip() and not line[0].isspace():
            decorator_count -= 1
        elif decorator_count == 0 and in_login and line.strip() and not line[0].isspace() and '@' not in line and 'def' not in line:
            break
        if len(login_lines) > 50:  # Safety limit
            break

print("Login function (lines with numbers):")
for line_num, line in login_lines:
    print(f"{line_num:3d}: {line}", end='')
