#!/usr/bin/env python3
"""Minimal targeted injection - no fancy regex."""

with open('app/main.py', 'r') as f:
    lines = f.readlines()

# Step 1: Add Request import - find "from fastapi import" line and add Request if not there
for i, line in enumerate(lines):
    if line.startswith('from fastapi import') and 'Request' not in line:
        # Add Request before the newline
        lines[i] = line.rstrip('\n') + ', Request\n'
        break

# Step 2: Add auth imports - find line with "from app.db" and insert before it
for i, line in enumerate(lines):
    if line.startswith('from app.db'):
        lines.insert(i, 'from app.auth import get_client_ip, check_rate_limit, check_lockout, record_login_attempt\n')
        break

# Step 3: Find login function and add rate limiting at the start
for i, line in enumerate(lines):
    if 'def login(' in line and 'request: LoginRequest' in line:
        # Find the end of docstring
        j = i + 1
        while j < len(lines) and '"""' not in lines[j]:
            j += 1
        if j < len(lines) and '"""' in lines[j]:
            j += 1  # Skip closing """
            # Find next non-empty line
            while j < len(lines) and lines[j].strip() == '':
                j += 1
            # Insert rate limiting code before business logic
            rate_limit_code = '''    # Rate limiting
    ip = get_client_ip(request.headers)
    if check_rate_limit(ip)[0]:
        raise HTTPException(status_code=429, detail="Too many")
    if check_lockout(ip)[0]:
        raise HTTPException(status_code=423, detail="Locked")
    
'''
            lines.insert(j, rate_limit_code)
        break

# Step 4: Add recording - find "raise VerificationError" and add record before it
for i, line in enumerate(lines):
    if 'raise VerificationError' in line:
        indent = len(line) - len(line.lstrip())
        lines.insert(i, ' ' * indent + 'record_login_attempt(ip, False)\n')
        break

# Step 5: Add recording on success - find "return LoginResponse" with token
for i, line in enumerate(lines):
    if 'return LoginResponse(token=' in line:
        indent = len(line) - len(line.lstrip())
        lines.insert(i, ' ' * indent + 'record_login_attempt(ip, True)\n')
        break

with open('app/main.py', 'w') as f:
    f.writelines(lines)

print('[OK] Done')
