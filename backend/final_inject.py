#!/usr/bin/env python3
"""Final robust rate limiting injection."""
import re

with open('app/main.py', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Ensure Request import
if 'from fastapi import' in content:
    # Find first fastapi import
    match = re.search(r'from fastapi import ([^\n]+)', content)
    if match and 'Request' not in match.group(1):
        old_import = match.group(0)
        new_import = old_import.rstrip() + ', Request'
        content = content.replace(old_import, new_import, 1)

# 2. Add auth imports before first route decorator
match = re.search(r'(@app\.)', content)
if match:
    pos = match.start()
    # Find last import before @app
    last_import_pos = content.rfind('\n', 0, pos)
    if 'from app.auth import' not in content[:pos]:
        auth_import = '\nfrom app.auth import get_client_ip, check_rate_limit, check_lockout, record_login_attempt\n'
        content = content[:last_import_pos] + auth_import + content[last_import_pos:]

# 3. Modify login function - find and replace the function body
# Pattern: find @app.post("/api/v1/auth/login"...) def login(...) -> LoginResponse:
# Then insert rate limit checks

pattern = r'(@app\.post\("/api/v1/auth/login"[^:]*?\n\s*def login\([^)]+\)\s*->\s*LoginResponse:\s*"""[^"]*""")\n(\s+)'
replacement = r'\1\n\2# Rate limiting\n\2client_ip = get_client_ip(request.headers)\n\2is_limited, _ = check_rate_limit(client_ip)\n\2if is_limited:\n\2    raise HTTPException(status_code=429, detail="Too many attempts")\n\2is_locked, _ = check_lockout(client_ip)\n\2if is_locked:\n\2    raise HTTPException(status_code=423, detail="Locked")\n\n\2'

content = re.sub(pattern, replacement, content, flags=re.DOTALL)

# 4. Add recording calls
content = re.sub(
    r'(\s+)raise VerificationError\(',
    r'\1record_login_attempt(client_ip, success=False)\n\1raise VerificationError(',
    content
)

content = re.sub(
    r'(\s+)return LoginResponse\(token=token_value\)',
    r'\1record_login_attempt(client_ip, success=True)\n\1return LoginResponse(token=token_value)',
    content
)

with open('app/main.py', 'w', encoding='utf-8') as f:
    f.write(content)

print('[OK] Injection complete')
