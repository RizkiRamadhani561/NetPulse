#!/usr/bin/env python
"""Inject rate limiting into login endpoint."""

import ast
import sys

code = open('app/main.py').read()

# Simple text-based insertion: find "def login(" and inject rate limiting after function signature
if 'def login(' not in code:
    print("[FAIL] Login function not found")
    sys.exit(1)

# Find the decorator before login
login_pos = code.find('def login(')
decorator_pos = code.rfind('@app.post', 0, login_pos)

# Find the end of the function signature
sig_end = code.find(':', login_pos) + 1
next_line_end = code.find('\n', sig_end) + 1

# Find first real code line (skip docstrings)
body_start = next_line_end
if code[body_start:].strip().startswith('"""'):
    docstring_end = code.find('"""', body_start + 3) + 3
    body_start = code.find('\n', docstring_end) + 1

# Rate limiting injection code
rate_limit_code = '''    # Rate limiting and lockout checks
    client_ip = get_client_ip(request.headers)
    
    is_limited, _ = check_rate_limit(client_ip)
    if is_limited:
        record_login_attempt(client_ip, success=False)
        return JSONResponse(
            status_code=429,
            content={"error": "Too many login attempts. Please try again later."},
        )
    
    is_locked, _ = check_lockout(client_ip)
    if is_locked:
        return JSONResponse(
            status_code=423,
            content={"error": "Account locked. Please try again in 15 minutes."},
        )
    
'''

# Add imports if needed
if 'from app.auth import' not in code and 'from app.auth import get_client_ip' not in code:
    # Insert after existing imports
    first_from = code.find('from app.')
    insert_pos = code.rfind('\n', 0, first_from) + 1
    code = code[:insert_pos] + 'from app.auth import get_client_ip, check_rate_limit, check_lockout, record_login_attempt\n' + code[insert_pos:]
    body_start += 100  # Adjust position after adding imports

# Also need Request from fastapi
if 'Request' not in code.split('from fastapi import')[1].split('\n')[0]:
    code = code.replace('from fastapi import Depends, FastAPI', 'from fastapi import Depends, FastAPI, Request')

# Inject rate limiting code
code = code[:body_start] + rate_limit_code + code[body_start:]

# Also need to add Request parameter to login function
code = code.replace(
    'def login(\n        db: Session,',
    'def login(\n        request: Request,\n        db: Session,'
)

# Record failed attempt after VerificationError
code = code.replace(
    '    except VerificationError:',
    '''    except VerificationError:
        record_login_attempt(client_ip, success=False)'''
)

# Record successful attempt before returning 200
# Find the return JSONResponse(status_code=200 in the login function
login_start = code.find('def login(')
login_end = code.find('\n\n@', login_start)
login_section = code[login_start:login_end]

if 'status_code=200' in login_section:
    # Record success before the return
    code = code.replace(
        '        return JSONResponse(\n            status_code=200,',
        '''        record_login_attempt(client_ip, success=True)
        return JSONResponse(
            status_code=200,''',
        1
    )

with open('app/main.py', 'w') as f:
    f.write(code)

print("[OK] Updated login endpoint with rate limiting")
