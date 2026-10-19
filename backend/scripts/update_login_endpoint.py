#!/usr/bin/env python
"""Update login endpoint dengan rate limiting checks."""

import re

with open('app/main.py', 'r') as f:
    content = f.read()

# Find login endpoint function
login_pattern = r'(@app\.post\("/api/v1/auth/login".*?\n    def login\([^)]+\) -> JSONResponse:)'
match = re.search(login_pattern, content, re.DOTALL)

if not match:
    print("Login endpoint not found!")
    exit(1)

endpoint_start = match.start()
endpoint_end = match.end()

# Find where the function body starts (after the decorator and signature)
body_start = content.find('\n', endpoint_end) + 1

# Find the first actual statement in the body (after docstring if any)
body_content = content[body_start:]
if body_content.strip().startswith('"""'):
    docstring_end = body_content.find('"""', 3) + 3
    first_stmt_idx = body_start + docstring_end + body_content[docstring_end:].find('\n')
else:
    first_stmt_idx = body_start

# Prepare the rate limiting checks to insert
rate_limit_code = '''    # Get client IP for rate limiting
    client_ip = request.client.host if request.client else "unknown"
    
    # Check rate limiting and lockout
    is_rate_limited, rate_reason = check_rate_limit(db, client_ip)
    if is_rate_limited:
        return JSONResponse(
            status_code=429,
            content={"error": "Too many attempts. Please try again later."},
        )
    
    is_locked, lock_reason = check_lockout(db, client_ip)
    if is_locked:
        return JSONResponse(
            status_code=423,
            content={"error": "Account locked due to too many failed attempts. Try again in 15 minutes."},
        )
    
'''

# Insert the rate limiting code after the function signature
new_content = content[:first_stmt_idx] + rate_limit_code + content[first_stmt_idx:]

# Also need to add request parameter to the login function if not present
# Update function signature to include request parameter
new_content = new_content.replace(
    'def login(\n        db: Session,\n        payload: LoginRequest,\n    ) -> JSONResponse:',
    'def login(\n        request: Request,\n        db: Session,\n        payload: LoginRequest,\n    ) -> JSONResponse:'
)

# Add Request import if not present
if 'from fastapi import' in new_content and 'Request' not in new_content.split('from fastapi import')[1].split('\n')[0]:
    new_content = new_content.replace(
        'from fastapi import Depends, FastAPI',
        'from fastapi import Depends, FastAPI, Request'
    )

# Now update the login attempt recording - find where password verification happens
# This should be after the password check
new_content = new_content.replace(
    '    except VerificationError:',
    '''    except VerificationError:
        record_login_attempt(db, client_ip, payload.username, success=False)'''
)

# Also add success recording after successful login
success_pattern = r'(        return JSONResponse\(\n            status_code=200,\n            headers=\{"Set-Cookie": cookie_header\},\n            content=.*?\n        \))'
new_content = re.sub(
    success_pattern,
    lambda m: f'        record_login_attempt(db, client_ip, payload.username, success=True)\n{m.group(1)}',
    new_content,
    count=1,
    flags=re.DOTALL
)

with open('app/main.py', 'w') as f:
    f.write(new_content)

print("✅ Updated login endpoint dengan rate limiting")
