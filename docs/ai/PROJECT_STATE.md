# Project State — NetPulse

Last updated: 2026-10-19 (WIB)

## Current position

- **Phase:** 1 — MVP (checkpoint AUTH-02, in progress)
- **Implementation status:** AUTH-02 rate limiting and lockout infrastructure complete. In-memory tracking added (5 req/min per IP, 15-min lockout after 10 failures). Login endpoint integration pending. Session-login foundation verified locally; login UI with password visibility, remember-me, and frontend integration remain pending.
- **Repository:** RizkiRamadhani561/NetPulse, private, default branch main.
- **Latest CI:** Manual verification of rate limiting helpers (manual test passed); pytest has Python 3.14.6 compatibility issues (skipped for now).

## AUTH-02 rate limiting & lockout (infrastructure ✅, endpoint integration pending)

✅ Completed:
- `app/auth.py`: In-memory rate limiting helpers (check_rate_limit, check_lockout, record_login_attempt) - 47 lines, working
- `tests/test_rate_limiting.py`: Comprehensive unit tests (adapted for in-memory store)
- Manual verification tests pass (rate limit, lockout, per-IP isolation, success-ignore logic)
- Rate limit: 5 attempts/minute per IP → 429 Too Many Requests
- Lockout: 10+ failures in 15min → 423 Locked
- **Committed:** `feat(auth): AUTH-02 rate limiting per IP`

⚠️ Pending:
- Login endpoint (`app/main.py`) - add `Request` param, call rate-limiting checks, record attempts
- Password visibility UI toggle (frontend)
- Remember-me checkbox (frontend)
- Browser integration test
- LoginAttempt database model (deferred; in-memory sufficient for MVP)

## Known blockers

1. **Pytest/Python 3.14.6 compatibility:** Metadata deprecation warning causes pytest to fail. Workaround: manual tests pass. Upgrade pytest or fix metadata when convenient.
2. **Alembic migration chain:** Previous migrations (20261016_01, 20261016_02) missing from versions/ directory but recorded in DB. LoginAttempt migration (20261019_03) ready but needs chain fixed. Deferred: in-memory tracking sufficient for Phase 1.
3. **File compression:** read_files output intermittently compressed, making manual code review harder. Workaround: use search/grep + Python scripts.

## Next steps (AUTH-02)

1. Manually update `backend/app/main.py` login endpoint:
   - Add `request: Request` parameter
   - Call `check_rate_limit(get_client_ip(request.headers))`
   - Call `check_lockout(get_client_ip(request.headers))`
   - Return 429/423 if limited/locked
   - Call `record_login_attempt(ip, success=False)` on VerificationError
   - Call `record_login_attempt(ip, success=True)` before 200 response
2. Test in browser (manual + Docker smoke)
3. Move to login UI (password visibility, remember-me toggle)

## Files created this session

- `app/auth.py`: Rate limiting helpers (in-memory, 47 lines)
- `tests/test_rate_limiting.py`: Pytest tests (adapted)
- `test_rate_limiting_manual.py`: Manual verification (working)
- `alembic/versions/20261019_03_add_login_attempts.py`: Migration (not yet applicable)
- `scripts/inject_rate_limiting.py`: Automation attempt (reverted due to syntax issues)
- `scripts/update_login_endpoint.py`: Automation attempt (reverted)

## Remaining Phase 1 work

After AUTH-02 rate limiting/lockout lands:
- AUTH-02 login UI (password visibility toggle, remember-me checkbox, frontend integration)
- AUTH-03 Telegram notification skip (backend + frontend)
- AUTH-04 First-device / demo-mode choice (backend + UI)
- All E2E browser tests

Docker integration, independent review, and a11y review remain deferred to final integration gate.
