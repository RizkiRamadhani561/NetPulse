"""Tests untuk AUTH-02 rate limiting dan lockout (in-memory)."""

import pytest
from datetime import datetime, timedelta
from app.auth import (
    check_rate_limit,
    check_lockout,
    record_login_attempt,
    _login_attempts,
    RATE_LIMIT_MAX_ATTEMPTS,
    LOCKOUT_THRESHOLD,
)


@pytest.fixture(autouse=True)
def clear_attempts():
    """Clear rate limiting state before each test."""
    _login_attempts.clear()
    yield
    _login_attempts.clear()


class TestRateLimiting:
    """Test IP-based rate limiting (5 attempts/minute)."""

    def test_rate_limit_under_threshold(self):
        """Under 5 attempts returns not limited."""
        ip = "192.168.1.1"
        for _ in range(4):
            record_login_attempt(ip, success=False)
        
        is_limited, reason = check_rate_limit(ip)
        assert not is_limited
        assert reason is None

    def test_rate_limit_at_threshold(self):
        """At 5 attempts returns limited."""
        ip = "192.168.1.1"
        for _ in range(5):
            record_login_attempt(ip, success=False)
        
        is_limited, reason = check_rate_limit(ip)
        assert is_limited
        assert reason == "rate_limit_exceeded"

    def test_rate_limit_per_ip(self):
        """Rate limit is per IP address."""
        ip1, ip2 = "192.168.1.1", "192.168.1.2"
        
        for _ in range(5):
            record_login_attempt(ip1, success=False)
        
        assert check_rate_limit(ip1)[0]  # ip1 limited
        assert not check_rate_limit(ip2)[0]  # ip2 not limited


class TestLockout:
    """Test account lockout (10 failures in 15 minutes)."""

    def test_lockout_under_threshold(self):
        """Under 10 failures returns not locked."""
        ip = "192.168.1.1"
        for _ in range(9):
            record_login_attempt(ip, success=False)
        
        is_locked, reason = check_lockout(ip)
        assert not is_locked
        assert reason is None

    def test_lockout_at_threshold(self):
        """At 10 failures returns locked."""
        ip = "192.168.1.1"
        for _ in range(10):
            record_login_attempt(ip, success=False)
        
        is_locked, reason = check_lockout(ip)
        assert is_locked
        assert reason == "account_locked"

    def test_lockout_ignores_success(self):
        """Successful attempts don't count toward lockout."""
        ip = "192.168.1.1"
        for _ in range(5):
            record_login_attempt(ip, success=False)
        for _ in range(10):
            record_login_attempt(ip, success=True)
        
        is_locked, _ = check_lockout(ip)
        assert not is_locked
