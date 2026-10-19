#!/usr/bin/env python3
"""
Inject rate limiting into login endpoint - comprehensive version.
Reads main.py, finds login function, adds rate limiting checks.
"""

import sys
import re

def inject_rate_limiting():
    # Read current main.py
    with open('app/main.py', 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    # Ensure Request is imported from fastapi
    imports_done = False
    for i, line in enumerate(lines):
        if line.strip().startswith('from fastapi import'):
            if 'Request' not in line:
                # Add Request to import
                lines[i] = line.rstrip() + ', Request\n'
            imports_done = True
            break
    
    # Add auth imports after db imports
    for i, line in enumerate(lines):
        if 'from app.db.models import' in line:
            # Insert auth imports after this line
            lines.insert(i + 1, 'from app.auth import get_client_ip, check_rate_limit, check_lockout, record_login_attempt\n')
            break
    
    # Find and modify login function
    login_start = None
    for i, line in enumerate(lines):
        if '@app.post("/api/v1/auth/login"' in line:
            # Find the function definition (should be within next few lines)
            for j in range(i, min(i + 10, len(lines))):
                if 'def login(' in lines[j]:
                    login_start = j
                    break
            break
    
    if login_start is None:
        print("[ERROR] Could not find login function")
        return False
    
    # Find the line after the function signature and docstring
    insert_at = login_start + 1
    
    # Skip docstring if present
    if '"""' in lines[insert_at]:
        # Find closing """
        for j in range(insert_at + 1, len(lines)):
            if '"""' in lines[j]:
                insert_at = j + 1
                break
    
    # Prepare rate limiting code
    rate_limiting_code = '''    # Rate limiting checks
    client_ip = get_client_ip(request.headers if hasattr(request, 'headers') else {})
    is_limited, _ = check_rate_limit(client_ip)
    if is_limited:
        raise HTTPException(status_code=429, detail="Too many login attempts")
    is_locked, _ = check_lockout(client_ip)
    if is_locked:
        raise HTTPException(status_code=423, detail="Account locked")
    
'''
    
    # Insert rate limiting code
    lines.insert(insert_at, rate_limiting_code)
    
    # Find and update VerificationError handling to log attempt
    for i in range(login_start, min(login_start + 50, len(lines))):
        if 'raise VerificationError' in lines[i]:
            # Add record_login_attempt before raise
            indent = len(lines[i]) - len(lines[i].lstrip())
            lines.insert(i, ' ' * indent + 'record_login_attempt(client_ip, success=False)\n')
            break
    
    # Find LoginResponse return and add successful record
    for i in range(login_start, min(login_start + 100, len(lines))):
        if 'return LoginResponse(' in lines[i] and 'token=' in lines[i]:
            indent = len(lines[i]) - len(lines[i].lstrip())
            lines.insert(i, ' ' * indent + 'record_login_attempt(client_ip, success=True)\n')
            break
    
    # Write back
    with open('app/main.py', 'w', encoding='utf-8') as f:
        f.writelines(lines)
    
    print("[OK] Rate limiting injected successfully")
    return True

if __name__ == '__main__':
    try:
        if inject_rate_limiting():
            sys.exit(0)
        else:
            sys.exit(1)
    except Exception as e:
        print(f"[ERROR] {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
