#!/usr/bin/env python3
"""Extract login function from main.py to a file."""

with open('app/main.py', 'r') as f:
    lines = f.readlines()

# Find login function
login_start = None
for i, line in enumerate(lines):
    if '@app.post("/api/v1/auth/login"' in line:
        login_start = i
        break

if login_start is None:
    print("Login function not found!")
    exit(1)

# Extract ~60 lines from decorator
login_end = min(login_start + 60, len(lines))
login_section = lines[login_start:login_end]

with open('login_function.txt', 'w') as f:
    for i, line in enumerate(login_section, login_start + 1):
        f.write(f"{i:3d}: {line}")

print(f"Extracted lines {login_start + 1} to {login_end} to login_function.txt")
