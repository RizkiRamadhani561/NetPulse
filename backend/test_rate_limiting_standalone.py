#!/usr/bin/env python3
"""Test rate limiting logic without full app."""

from app.auth import (
    check_rate_limit,
    check_lockout,
    record_login_attempt,
    _login_attempts,
)

# Clear state
_login_attempts.clear()

# Simulate login attempts
print("Testing rate limiting logic...")
ip = "192.168.1.100"

# Simulate 5 failed attempts
for i in range(5):
    record_login_attempt(ip, success=False)
    is_limited, reason = check_rate_limit(ip)
    is_locked, lock_reason = check_lockout(ip)
    print(f"  Attempt {i+1}: limited={is_limited}, locked={is_locked}")

# Should be limited now
is_limited, _ = check_rate_limit(ip)
assert is_limited, "Should be rate limited after 5 attempts"
print("[✓] Rate limiting triggered correctly")

# Test lockout
_login_attempts.clear()
for i in range(10):
    record_login_attempt(ip, success=False)

is_locked, _ = check_lockout(ip)
assert is_locked, "Should be locked after 10 failures"
print("[✓] Lockout triggered correctly")

# Test successful doesn't count
_login_attempts.clear()
for i in range(5):
    record_login_attempt(ip, success=False)
for i in range(10):
    record_login_attempt(ip, success=True)

is_locked, _ = check_lockout(ip)
assert not is_locked, "Successful attempts shouldn't count"
print("[✓] Successful attempts ignored correctly")

print("\n[SUCCESS] All rate limiting logic verified!")
