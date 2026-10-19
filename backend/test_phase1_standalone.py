#!/usr/bin/env python3
"""Standalone rate limiting tests - no pytest required."""

import sys
import time
from app.auth import (
    check_rate_limit,
    check_lockout,
    record_login_attempt,
    _login_attempts,
)

def test_rate_limiting():
    """Test that rate limiting works correctly."""
    print("\n[TEST] Rate Limiting (5 attempts per minute)")
    _login_attempts.clear()
    
    ip = "192.168.1.100"
    
    # Check rate limit before each of 5 attempts - all should pass
    for i in range(5):
        is_limited, _ = check_rate_limit(ip)
        assert not is_limited, f"Should not be limited at attempt {i+1}"
        record_login_attempt(ip, success=False)
    
    # 6th check should be rate limited
    is_limited, reason = check_rate_limit(ip)
    assert is_limited, "Should be rate limited after 5 attempts"
    print("  [OK] Rate limit triggered at 6th attempt (after 5 recorded)")

def test_lockout():
    """Test that lockout works after 10 failed attempts."""
    print("\n[TEST] Lockout (10 failures in 15 minutes)")
    _login_attempts.clear()
    
    ip = "192.168.1.101"
    
    # Record 10 failed attempts
    for i in range(10):
        record_login_attempt(ip, success=False)
    
    # Should be locked
    is_locked, reason = check_lockout(ip)
    assert is_locked, "Should be locked after 10 failures"
    print("  [OK] Lockout triggered after 10 failures")

def test_per_ip_isolation():
    """Test that rate limiting is per-IP."""
    print("\n[TEST] Per-IP Isolation")
    _login_attempts.clear()
    
    ip1 = "192.168.1.200"
    ip2 = "192.168.1.201"
    
    # Attempt 5 times from IP1
    for i in range(5):
        record_login_attempt(ip1, success=False)
    
    # IP1 should be limited
    is_limited_1, _ = check_rate_limit(ip1)
    assert is_limited_1, "IP1 should be limited"
    
    # IP2 should NOT be limited
    is_limited_2, _ = check_rate_limit(ip2)
    assert not is_limited_2, "IP2 should not be limited"
    
    print("  [OK] Rate limiting is per-IP")

def test_success_doesnt_count():
    """Test that successful attempts don't count towards lockout."""
    print("\n[TEST] Success Attempts Don't Count")
    _login_attempts.clear()
    
    ip = "192.168.1.202"
    
    # Record 5 failures and 10 successes
    for i in range(5):
        record_login_attempt(ip, success=False)
    for i in range(10):
        record_login_attempt(ip, success=True)
    
    # Should NOT be locked (only 5 failures)
    is_locked, _ = check_lockout(ip)
    assert not is_locked, "Should not be locked with only 5 failures"
    
    print("  [OK] Success attempts correctly ignored")

def test_imports():
    """Test that all necessary modules import correctly."""
    print("\n[TEST] Module Imports")
    try:
        from fastapi import HTTPException
        from app.auth import get_client_ip
        print("  [OK] All imports successful")
    except ImportError as e:
        print(f"  [FAIL] Import error: {e}")
        raise

if __name__ == '__main__':
    print("=" * 60)
    print("RATE LIMITING TESTS (STANDALONE)")
    print("=" * 60)
    
    try:
        test_imports()
        test_rate_limiting()
        test_lockout()
        test_per_ip_isolation()
        test_success_doesnt_count()
        
        print("\n" + "=" * 60)
        print("[OK] ALL TESTS PASSED")
        print("=" * 60)
        sys.exit(0)
    except AssertionError as e:
        print(f"\n[FAIL] {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\n[ERROR] {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
