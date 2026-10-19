#!/usr/bin/env python3
"""Verify Phase 1 implementation."""

import json
import sys

print("=" * 60)
print("PHASE 1 VERIFICATION AUDIT")
print("=" * 60)

# 1. Check AUTH-02 rate limiting integration
print("\n[1] AUTH-02 RATE LIMITING")
with open('app/main.py') as f:
    main_content = f.read()

checks = {
    'check_rate_limit import': 'from app.auth import' in main_content and 'check_rate_limit' in main_content,
    'check_lockout import': 'check_lockout' in main_content,
    'record_login_attempt import': 'record_login_attempt' in main_content,
    'Request parameter': 'Request' in main_content and 'from fastapi import' in main_content,
    'get_client_ip import': 'get_client_ip' in main_content,
}

for check_name, result in checks.items():
    status = "[OK]" if result else "[FAIL]"
    print(f"  {status} {check_name}")

# 2. Check auth.py exists and has rate limiting
print("\n[2] AUTH.PY RATE LIMITING LOGIC")
try:
    with open('app/auth.py') as f:
        auth_content = f.read()
    
    auth_checks = {
        'check_rate_limit function': 'def check_rate_limit' in auth_content,
        'check_lockout function': 'def check_lockout' in auth_content,
        'record_login_attempt function': 'def record_login_attempt' in auth_content,
        'get_client_ip function': 'def get_client_ip' in auth_content,
        'HTTPException import': 'HTTPException' in auth_content,
    }
    
    for check_name, result in auth_checks.items():
        status = "[OK]" if result else "[FAIL]"
        print(f"  {status} {check_name}")
except FileNotFoundError:
    print("  [FAIL] app/auth.py NOT FOUND")
    auth_checks = {}

# 3. Check tests exist
print("\n[3] UNIT TESTS")
try:
    with open('tests/test_rate_limiting.py') as f:
        test_content = f.read()
    
    test_checks = {
        'Rate limit test': 'def test_' in test_content and 'rate' in test_content.lower(),
        'Lockout test': 'lockout' in test_content.lower(),
        'Per-IP isolation': 'ip' in test_content.lower(),
    }
    
    for check_name, result in test_checks.items():
        status = "[OK]" if result else "[FAIL]"
        print(f"  {status} {check_name}")
except FileNotFoundError:
    print("  [FAIL] tests/test_rate_limiting.py NOT FOUND")
    test_checks = {}

# 4. Check frontend
print("\n[4] FRONTEND")
import os
frontend_login = os.path.exists('../frontend/src/components/login-form.tsx') or \
                 os.path.exists('../frontend/src/app/auth/login/page.tsx')
status = "[OK]" if frontend_login else "[MISSING]"
print(f"  {status} Login component")

# 5. Syntax check
print("\n[5] SYNTAX CHECKS")
import py_compile

syntax_ok = True
for filepath in ['app/main.py', 'app/auth.py']:
    try:
        py_compile.compile(filepath, doraise=True)
        print(f"  [OK] {filepath}")
    except py_compile.PyCompileError as e:
        print(f"  [FAIL] {filepath}: {str(e)[:50]}")
        syntax_ok = False

print("\n" + "=" * 60)
print("SUMMARY")
print("=" * 60)

all_checks_pass = all(checks.values()) and all(auth_checks.values() if auth_checks else [])
if all_checks_pass and syntax_ok:
    print("[OK] All Phase 1 AUTH-02 checks PASSED")
else:
    print("[FAIL] Some checks FAILED - review above")
    sys.exit(1)

