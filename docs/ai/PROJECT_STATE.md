# Project State — NetPulse

Last updated: 2026-11-24 (WIB)

## Current position

- **Phase:** 1 — MVP; AUTH-02 MVP slice complete, remaining Phase 1 work is AUTH-03, AUTH-04, and final integration gates.
- **Implementation status:** In-memory rate limiting and lockout are integrated into login (5 attempts/minute per IP, 15-minute lockout after 10 failures). The Next.js login proxy forwards the backend HttpOnly session cookie. The login UI uses the backend username/remember-me contract. The dashboard shell now loads its missing visual styles in the live app, including responsive sidebar, metric cards, panels, graph empty state, and footer.
- The dashboard UI/UX refresh is integrated with teal/slate tokens, Indonesian/English copy, keyboard-visible focus behavior, and reduced-motion support. Monitoring data remains intentionally empty until the device/collector phase is implemented.
- **Repository:** RizkiRamadhani561/NetPulse, private, default branch main.

## AUTH-02 rate limiting & lockout (verified for MVP slice)

Completed:

- `backend/app/auth.py`: UTC-aware in-memory tracking and per-IP cleanup.
- `backend/app/main.py`: checks rate limit and lockout before authentication, records failed and successful attempts.
- `backend/tests/test_setup.py`: endpoint regression proves the sixth attempt from one IP returns 429 before authentication.
- `frontend/src/app/api/v1/auth/login/route.ts`: same-origin proxy forwards `Set-Cookie` without exposing the session token to JavaScript.
- `frontend/src/app/auth/login/page.tsx`: username payload, remember-me payload, password visibility, accessible error/live status, autocomplete, and loading state.
- `frontend/src/app/layout.tsx`: supplied `netpulse-ui-kit/css/netpulse.css` is integrated through the local app stylesheet.
- Dashboard icon/type contracts were repaired; missing menu, chevron, search, theme, and bell symbols were added.

## Evidence (2026-11-24)

- ✅ Ruff check and format for changed backend files.
- ✅ mypy for backend app.
- ✅ 29 backend tests with the local Python 3.14 pytest compatibility workaround.
- ✅ Frontend TypeScript typecheck.
- ✅ Next.js production build.
- ✅ `powershell.exe -ExecutionPolicy Bypass -File scripts/verify.ps1 -Mode quick` (0 failures, 0 warnings; report under `docs/ai/verification/local-2026-11-24-161153/`).
- ✅ Editor diagnostics for changed files: no errors.
- ✅ Desktop login browser snapshot inspected: labels, focusable controls, password toggle, remember-me, and error region present.
- ⚠️ Production axe harness generated an empty report (`failures: []`, `auditResults: []`); no axe pass claimed.
- ⚠️ Mobile screenshot inspection did not complete because the browser page session closed; no mobile pass claimed.

## Known blockers and limitations

1. The pytest/metadata combination on Python 3.14.6 can fail during collection/reporting; the focused verification disables the incompatible metadata/cache plugins. This is an environment/tooling issue, not a test bypass in project configuration.
2. Alembic migration chain still lacks historical `20261016_01` and `20261016_02` files in the working tree; LoginAttempt persistence remains deferred because in-memory tracking is sufficient for this MVP slice.
3. Docker Compose and isolated lab runtime remain deferred until final integration.
4. Successful browser login E2E, axe/mobile inspection, AUTH-03, and AUTH-04 remain open.

## Next steps (Phase 1)

1. Add a successful browser login test against a seeded local API and inspect the session cookie.
2. Implement AUTH-03 Telegram notification skip and AUTH-04 first-device/demo choice.
3. Run the final Docker/isolated-lab and full browser/a11y gates.
