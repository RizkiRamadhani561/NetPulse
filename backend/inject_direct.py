#!/usr/bin/env python3
"""Direct string replacement for rate limiting injection."""

# Read file
with open('app/main.py', 'r') as f:
    content = f.read()

# 1. Add Request to fastapi imports
content = content.replace(
    'from fastapi import ',
    'from fastapi import Request, '
)

# 2. Add auth imports (find the db import line and add after it)
content = content.replace(
    'from app.db.models import',
    'from app.auth import get_client_ip, check_rate_limit, check_lockout, record_login_attempt\nfrom app.db.models import'
)

# 3. Modify login function - add HTTPException import if needed
if 'from fastapi import' in content and 'HTTPException' not in content.split('from fastapi import')[1].split('\n')[0]:
    content = content.replace(
        'from fastapi import Request,',
        'from fastapi import Request, HTTPException,'
    )

# 4. Insert rate limiting code right after the function definition
# Find: @app.post("/api/v1/auth/login", tags=["auth"])
#       def login(
# And insert rate limiting after the function body starts

old_login = '''    def login(
        request: LoginRequest, session: Annotated[Session, Depends(get_session)]
    ) -> LoginResponse:
        """Login endpoint - returns HttpOnly session cookie."""'''

new_login = '''    def login(
        request_obj: Request, creds: LoginRequest = Body(...), session: Annotated[Session, Depends(get_session)] = Depends()
    ) -> LoginResponse:
        """Login endpoint - returns HttpOnly session cookie."""
        # Rate limiting
        client_ip = get_client_ip(request_obj.headers)
        is_limited, _ = check_rate_limit(client_ip)
        if is_limited:
            raise HTTPException(status_code=429, detail="Too many login attempts")
        is_locked, _ = check_lockout(client_ip)
        if is_locked:
            raise HTTPException(status_code=423, detail="Account locked")
        request = creds'''

content = content.replace(old_login, new_login)

# 5. Record failed attempt before VerificationError
content = content.replace(
    '        raise VerificationError(',
    '        record_login_attempt(client_ip, success=False)\n        raise VerificationError('
)

# 6. Record successful attempt before returning token
content = content.replace(
    '        return LoginResponse(token=token_value)',
    '        record_login_attempt(client_ip, success=True)\n        return LoginResponse(token=token_value)'
)

# Write back
with open('app/main.py', 'w') as f:
    f.write(content)

print("[OK] Rate limiting injection completed")
