#!/usr/bin/env python
"""Manual test untuk rate limiting functions."""

import sys
sys.path.insert(0, 'app')

from auth import (
    check_rate_limit,
    check_lockout,
    record_login_attempt,
    _login_attempts,
)

def test_rate_limit():
    """Test rate limiting."""
    _login_attempts.clear()
    
    ip = "192.168.1.1"
    
    # Under limit
    for _ in range(4):
        record_login_attempt(ip, success=False)
    is_limited, reason = check_rate_limit(ip)
    assert not is_limited, f"Should not be limited at 4 attempts, got {reason}"
    print("[PASS] Rate limit not triggered at 4 attempts")
    
    # At limit
    record_login_attempt(ip, success=False)
    is_limited, reason = check_rate_limit(ip)
    assert is_limited, f"Should be limited at 5 attempts, got {reason}"
    assert reason == "rate_limit_exceeded"
    print("[PASS] Rate limit triggered at 5 attempts")
    
    # Different IP not limited
    is_limited, _ = check_rate_limit("192.168.1.2")
    assert not is_limited
    print("[PASS] Rate limit per-IP isolation works")

def test_lockout():
    """Test lockout."""
    _login_attempts.clear()
    
    ip = "192.168.1.1"
    
    # Under lockout threshold
    for _ in range(9):
        record_login_attempt(ip, success=False)
    is_locked, reason = check_lockout(ip)
    assert not is_locked, f"Should not be locked at 9 failures, got {reason}"
    print("[PASS] Lockout not triggered at 9 failures")
    
    # At lockout threshold
    record_login_attempt(ip, success=False)
    is_locked, reason = check_lockout(ip)
    assert is_locked, f"Should be locked at 10 failures, got {reason}"
    assert reason == "account_locked"
    print("[PASS] Lockout triggered at 10 failures")
    
    # Successful attempts don't count
    _login_attempts.clear()
    for _ in range(5):
        record_login_attempt(ip, success=False)
    for _ in range(10):
        record_login_attempt(ip, success=True)
    is_locked, _ = check_lockout(ip)
    assert not is_locked
    print("[PASS] Successful attempts don't count toward lockout")

if __name__ == '__main__':
    try:
        test_rate_limit()
        test_lockout()
        print("\n[SUCCESS] All rate limiting tests passed")
    except AssertionError as e:
        print(f"\n[FAILED] {e}")
        sys.exit(1)
