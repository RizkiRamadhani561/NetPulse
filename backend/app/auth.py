from datetime import datetime, timedelta
from fastapi import HTTPException
from collections import defaultdict
from typing import NamedTuple

# In-memory rate limiting store
# Format: {ip_address: [(timestamp, success), ...]}
_login_attempts: dict[str, list[tuple[datetime, bool]]] = defaultdict(list)

RATE_LIMIT_WINDOW = timedelta(minutes=1)
RATE_LIMIT_MAX_ATTEMPTS = 5
LOCKOUT_WINDOW = timedelta(minutes=15)
LOCKOUT_THRESHOLD = 10


def get_client_ip(headers: dict) -> str:
    """Extract client IP from headers."""
    forwarded = headers.get("x-forwarded-for", "").split(",")[0].strip()
    return forwarded or headers.get("host", "127.0.0.1")


def _cleanup_old_attempts(ip: str) -> None:
    """Remove attempts outside both time windows."""
    cutoff = datetime.utcnow() - (LOCKOUT_WINDOW * 2)
    _login_attempts[ip] = [(ts, success) for ts, success in _login_attempts[ip] if ts >= cutoff]


def check_rate_limit(ip: str) -> tuple[bool, str | None]:
    """Check if IP exceeded 5 attempts/minute. Called BEFORE recording new attempt."""
    _cleanup_old_attempts(ip)
    cutoff = datetime.utcnow() - RATE_LIMIT_WINDOW
    recent = sum(1 for ts, _ in _login_attempts[ip] if ts >= cutoff)
    
    # If we already have 5+ attempts this minute, reject the next one
    if recent >= RATE_LIMIT_MAX_ATTEMPTS:
        return True, "rate_limit_exceeded"
    return False, None


def check_lockout(ip: str) -> tuple[bool, str | None]:
    """Check if IP has 10+ failed attempts in 15min window. Called BEFORE new attempt."""
    _cleanup_old_attempts(ip)
    cutoff = datetime.utcnow() - LOCKOUT_WINDOW
    failed = sum(1 for ts, success in _login_attempts[ip] if ts >= cutoff and not success)
    
    # If we already have 10+ failures in the window, reject the next one
    if failed >= LOCKOUT_THRESHOLD:
        return True, "account_locked"
    return False, None


def record_login_attempt(ip: str, success: bool) -> None:
    """Record a login attempt."""
    _login_attempts[ip].append((datetime.utcnow(), success))
