#!/usr/bin/env python
"""Inject rate limiting into login endpoint."""

import re

with open('app/main.py', 'r') as f:
    content = f.read()

# Step 1: Add Request import if not present
if 'from fastapi import' in content and 'Request' not in content:
    content = re.sub(
        r'(from fastapi import [^)]*)',
        lambda m: m.group(1).replace(')', ', Request)') if ')' in m.group(1) else m.group(1) + ', Request',
        content,
        count=1
    )

# Step 2: Add auth imports
if 'from app.auth import' not in content:
    # Find the line with other app imports
    content = re.sub(
        r'(from app\.db)',
        r'from app.auth import get_client_ip, check_rate_limit, check_lockout, record_login_attempt\nfrom app.db',
        content,
        count=1
    )

# Step 3: Add rate limit checks in login function
# Find the login function and add checks at the start
login_pattern = r'(@app\.post\("/api/v1/auth/login".*?\n\s+def login\(\s+request: LoginRequest, session: Annotated\[Session, Depends\(get_session\)\]\s+\) -> LoginResponse:'
auth_checks = '''    # Rate limiting checks
    client_ip = get_client_ip(request.headers if hasattr(request, 'headers') else {})
    
    # Check rate limit (5 attempts/minute)
    is_limited, limit_reason = check_rate_limit(client_ip)
    if is_limited:
        raise HTTPException(status_code=429, detail="Too many login attempts. Please try again later.")
    
    # Check lockout (10 failures in 15 minutes)
    is_locked, lockout_reason = check_lockout(client_ip)
    if is_locked:
        raise HTTPException(status_code=423, detail="Account temporarily locked due to too many failed attempts.")
    
    try:'''

# Find login function and inject checks
def inject_after_func_def(text):
    pattern = r'(    def login\(\s+request: LoginRequest, session: Annotated\[Session, Depends\(get_session\)\]\s+\) -> LoginResponse:)\n(\s+""".*?""")?'
    
    def replacer(m):
        func_def = m.group(1)
        docstring = m.group(2) if m.group(2) else ''
        return func_def + '\n' + docstring + '\n' + auth_checks
    
    return re.sub(pattern, replacer, text, flags=re.DOTALL)

content = inject_after_func_def(content)

# Step 4: Wrap existing logic in try block and add except
# Find the end of login function and add record_login_attempt calls
content = re.sub(
    r'(raise VerificationError\()',
    r'record_login_attempt(client_ip, success=False)\n        \1',
    content
)

content = re.sub(
    r'(return LoginResponse\(token=token_value\))',
    r'record_login_attempt(client_ip, success=True)\n        \1',
    content
)

with open('app/main.py', 'w') as f:
    f.write(content)

print("[OK] Rate limiting injected into login endpoint")
