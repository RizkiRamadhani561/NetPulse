#!/usr/bin/env python3
"""Use AST to safely modify login function."""
import ast
import inspect

# Read original file
with open('app/main.py', 'r') as f:
    original = f.read()

# Parse AST
tree = ast.parse(original)

# Find the login function
login_func = None
login_lineno = None
for node in ast.walk(tree):
    if isinstance(node, ast.FunctionDef) and node.name == 'login':
        login_func = node
        login_lineno = node.lineno
        break

if login_func:
    print(f"Found login function at line {login_lineno}")
    print(f"  Args: {[arg.arg for arg in login_func.args.args]}")
    print(f"  Body starts: line {login_func.body[0].lineno if login_func.body else '?'}")
    print(f"  Body ends: line {login_func.end_lineno}")
else:
    print("Login function not found!")
    exit(1)

# Now do surgical string-based replacements
lines = original.split('\n')

# Find and modify
result_lines = []
i = 0
while i < len(lines):
    line = lines[i]
    
    # Add imports at top
    if i == 0 or (i < 20 and 'from fastapi import' in line and 'Request' not in line):
        if 'from fastapi import' in line and 'Request' not in line:
            # Add Request
            if '(' in line:
                line = line.rstrip(')')  + ', Request)'
            else:
                line = line + ', Request'
    
    # Add auth imports
    if 'from app.db.models import' in line:
        result_lines.append(line)
        i += 1
        result_lines.append('from app.auth import get_client_ip, check_rate_limit, check_lockout, record_login_attempt')
        continue
    
    # Modify login function - add rate limit checks after docstring
    if login_lineno and i == login_lineno - 1:  # Found the decorator/def
        result_lines.append(line)
        i += 1
        # Add function def and docstring
        while i < len(lines) and '"""' not in lines[i]:
            result_lines.append(lines[i])
            i += 1
        # Add docstring
        if i < len(lines) and '"""' in lines[i]:
            result_lines.append(lines[i])
            i += 1
            # Find closing """
            while i < len(lines) and '"""' not in lines[i]:
                result_lines.append(lines[i])
                i += 1
            if i < len(lines):
                result_lines.append(lines[i])
                i += 1
        
        # Now add rate limiting code
        result_lines.append('        # Rate limiting checks')
        result_lines.append('        client_ip = get_client_ip(request.headers)')
        result_lines.append('        is_limited, _ = check_rate_limit(client_ip)')
        result_lines.append('        if is_limited:')
        result_lines.append('            raise HTTPException(status_code=429, detail="Too many login attempts")')
        result_lines.append('        is_locked, _ = check_lockout(client_ip)')
        result_lines.append('        if is_locked:')
        result_lines.append('            raise HTTPException(status_code=423, detail="Account locked")')
        result_lines.append('')
        continue
    
    # Record failed/successful attempts
    if 'raise VerificationError' in line:
        indent = len(line) - len(line.lstrip())
        result_lines.append(' ' * indent + 'record_login_attempt(client_ip, success=False)')
    
    if 'return LoginResponse(token=' in line:
        indent = len(line) - len(line.lstrip())
        result_lines.append(' ' * indent + 'record_login_attempt(client_ip, success=True)')
    
    result_lines.append(line)
    i += 1

# Write result
with open('app/main.py', 'w') as f:
    f.write('\n'.join(result_lines))

print("[OK] Login function modified with rate limiting")
