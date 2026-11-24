# Session Log

## 2026-11-24 (WIB) — Local admin password reset utility

- Browser returned HTTP 401 for `admin`; read-only database inspection confirmed the local admin username is `ikii`.
- Added `backend/scripts/reset_admin_password.py`, which prompts for a new password with `getpass`, validates confirmation and the 12-character minimum, and updates only the Argon2 password hash for `ikii`.
- No password was received or stored in chat. The utility passed Python syntax compilation; the operator must run it locally to enter the new password.

## 2026-11-24 (WIB) — Complete AUTH-02 MVP slice and UI kit integration

- Booted from the repository state: Phase 1 was active, AUTH-02 state text was stale, and the working tree contained login/UI-kit/dashboard changes.
- Double-check found the rate-limit helpers imported but unused in `backend/app/main.py`; login also had a frontend/API contract mismatch (`email` plus token body versus `username` plus HttpOnly cookie).
- Added endpoint enforcement and recording, a same-origin Next.js login proxy, corrected login form semantics and error handling, restored the setup root route, and imported the supplied UI kit stylesheet.
- Fixed dashboard icon/type mismatches exposed by TypeScript and added the symbols referenced by the layout. Removed the Python 3.14 `utcnow()` deprecation from auth tracking.
- Evidence: Ruff and mypy pass; 29 backend tests pass; frontend typecheck and Next production build pass; editor diagnostics report no errors; desktop login browser snapshot was inspected.
- The first production build attempt was invalidated by a concurrently running dev server corrupting `.next`; the generated `frontend/.next` directory was removed and the serial clean build then passed with routes `/`, `/auth/login`, `/api/setup`, `/api/health`, and `/api/v1/auth/login`.
- The project quick verifier initially found four structural token/config failures; setting `jsx: react-jsx`, adding the required design aliases, and adding the reduced-motion rule produced a clean 0-failure/0-warning quick report.
- Partial/remaining: production axe harness generated an empty audit result, mobile screenshot inspection did not complete, Docker is still deferred, and AUTH-03/AUTH-04 remain for Phase 1.

## 2026-10-16 (WIB) — Initial GitHub push and Phase 0 foundation

- Checked the remote repository: private repository, default branch `main`, and an initially empty tree. The user changed visibility to private during the process.
- Added the project overview, a Phase 0 source scaffold, safety defaults, API liveness/readiness endpoints, bilingual Next.js dashboard shell, Docker Compose setup, isolated lab fixtures, basic CI, contribution/security notes, and AI memory/spec files.
- First CI run revealed two Ruff findings (test import order and one string-suffix condition), a formatter mismatch, and a Gitleaks checkout setup problem. Fixed the import/lint condition and added checkout to the secret-scanning job; formatted `scripts/verify_project.py` without weakening checks.
- Generated actual dependency lockfiles on GitHub Actions using uv 0.10.0 with Python 3.14.8 and Node 24.22.0/npm. Both `backend/uv.lock` and `frontend/package-lock.json` were committed at [285a8b6](https://github.com/RizkiRamadhani561/NetPulse/commit/285a8b6d3154284c3308e82b80b52f60ae24cbb1).
- A GitHub Actions run completed successfully for backend checks, frontend typecheck/build/audit, and secret scanning before the next lockfile-enforcement update.
- Updated CI and verification scripts to consume the lockfiles, use a locked backend install, and include a default Docker Compose smoke test. The smoke job checks API liveness, frontend health/home page, and the documented 503 readiness response.
- Removed the temporary lockfile resolver workflow after the lockfiles were committed, to avoid leaving a workflow with write access in the repository.
- Runtime tests on local Docker/Windows, the lab overlay, Storybook, visual/accessibility review, and independent review remain open.

### Next

- Inspect the latest Actions run for locked installs, formatting/lint/tests, secret scan, and Docker Compose smoke.
- Run quick verification on Windows and test the default Compose stack and opt-in internal lab.
- Fix any findings before marking Phase 0 complete.

## 2026-10-16 (WIB) — Locked Docker installs and smoke-test follow-up

- The repository now includes the original master specification at `PROMPT.md`; the source was read from the user-provided v2 prompt attachment.
- GitHub Actions resolved `backend/uv.lock` and `frontend/package-lock.json`, and the lockfiles are tracked in `main`. The temporary lockfile resolver workflow was removed.
- CI was changed to use `uv sync --locked`, `uv run --locked`, and `npm ci`, and a default Docker Compose smoke job was added.
- The initial smoke attempt successfully built the API image from the locked Python graph. The frontend image build hit npm registry `ECONNRESET` during `npm ci`; this is recorded as an open blocker while retry settings are added.
- Ruff found a single E501 line in `scripts/verify_project.py`; the message was shortened without changing the check.
- Still not verified: successful container smoke after the retry change, Windows Docker Desktop startup, the isolated lab overlay, Storybook, UI accessibility checks, and independent review.

## 2026-10-16 (WIB) — Formatting and container retry follow-up

- Ruff lint passed with the locked dependency environment. The formatter then reported multiple style differences in `scripts/verify_project.py`; these are being aligned with the installed Ruff formatter rather than relaxing the check.
- The Docker smoke built the API image successfully, but frontend dependency download failed with npm registry `ECONNRESET`. Added five retries with increasing backoff/timeouts to both frontend Docker stages. The retry's effect remains to be confirmed by CI.
- The project status and blocker log now distinguish the confirmed API image build from the still-failing web image build.

## 2026-10-16 (WIB) — Compose readiness and smoke diagnostics

- Ruff lint in the latest attempt identified that the conditional `.gitignore` read needed a short intermediate path variable to satisfy the 100-character rule. The checker logic itself was not relaxed.
- A container smoke run built the API image and started the services, but a smoke request ended with curl error 56 (connection reset by peer). The Compose `web` service had no healthcheck, so `docker compose up --wait` could treat it as ready before Next.js was accepting requests.
- Added a `web` HTTP healthcheck, connection-reset retries in the Linux smoke script, and container logs on smoke failure. The PowerShell verifier now retries endpoint checks with its own loop for older Windows curl builds.
- These changes are awaiting a new CI result.

## 2026-10-16 (WIB) — Final structural-check formatting fix

- The locked CI Ruff lint passed, and Ruff format pointed to one remaining multi-line warning in `scripts/verify_project.py`. It has been changed to Ruff's one-line form; the warning text remains short and the check is unchanged.
- The latest workflow also exercises the web healthcheck and prints container logs if a smoke test fails. Its final result is still pending.

## 2026-10-16 (WIB) — Bounded Docker smoke checks

- Added `--wait-timeout 180` to CI and local full-verification Compose startup commands so an unhealthy service cannot leave verification waiting indefinitely.
- The PowerShell verifier captures Compose service status and logs if stack startup or healthchecks fail. CI and the Bash verifier also collect recent container logs before cleanup on failure.
- Latest CI at the time of this entry: backend checks passed; frontend and Gitleaks passed; Docker smoke was still running. Record the definitive Docker result after the current run finishes.

## 2026-10-16 (WIB) — Fix Compose web startup permissions

- Investigated failed GitHub Actions run [38801005332](https://github.com/RizkiRamadhani561/NetPulse/actions/runs/38801005332). Both API and web images built; API health was healthy; frontend health never passed.
- Container logs showed `EACCES: permission denied, open '/app/tsconfig.json'` from Next.js 16.4. The development container runs as non-root `node` and the source tree is bind-mounted; the config lacked the `.next/dev/types/**/*.ts` include which Next.js uses for its isolated development build.
- Added both `.next/types/**/*.ts` and `.next/dev/types/**/*.ts` as explicit required entries in the frontend TypeScript configuration. Added a structural regression check so future changes cannot omit either path unnoticed.
- Updated BUGS/PROJECT_STATE to record the exact failure and the planned retest. The fix is not marked resolved until the next Docker smoke test passes.

## 2026-10-16 (WIB) — Checker formatting follow-up

- The structural checker now requires both Next.js development and production generated-type include patterns in `frontend/tsconfig.json`, matching the startup failure evidence.
- The next CI run flagged one Ruff formatting preference in the new check; adjusted the conditional assignment to Ruff's canonical form without changing its behavior.
- Runtime fix remains pending until Docker Compose smoke succeeds.

## 2026-10-16 (WIB) — Complete Next.js 16.4 TypeScript defaults

- The first config correction preconfigured both generated type include patterns, but source review of the exact Next.js v16.4.0 implementation showed that jsx=preserve is also rewritten: v16.4.0 requires jsx=react-jsx.
- Changed the JSX runtime to react-jsx and extended the structural regression check to require it plus both .next/types/**/*.ts and .next/dev/types/**/*.ts.
- Reference: https://github.com/vercel/next.js/blob/v16.4.0/packages/next/src/lib/typescript/writeConfigurationDefaults.ts
- The new commit triggers another CI run. BUG-004 remains open until Docker Compose smoke confirms the web container becomes healthy and the HTTP checks pass.

## 2026-10-16 (WIB) — Bound smoke-test retries

- The latest run after preconfiguring Next.js 16.4 defaults had passed backend checks, frontend checks, and secret scanning; Docker Compose smoke still had no final result at the last check.
- Reduced the Linux smoke and Bash full-verification HTTP retry count from 30 to 5. Compose now waits for the API/web healthchecks before those requests, so 30 retries per endpoint were excessive and delayed actionable failure logs.
- Healthchecks, API liveness, frontend health/home requests, and the expected 503 readiness response remain required. This is only a retry bound, not a skipped assertion.

## 2026-10-16 (WIB) — Isolate Next.js generated declaration file

- Investigated failed run [38803517944](https://github.com/RizkiRamadhani561/NetPulse/actions/runs/38803517944). Both images built and the API stayed healthy; the web healthcheck timed out because Next.js 16.4 threw `EACCES` opening `/app/next-env.d.ts`.
- The development service bind-mounts the host's `frontend/` over `/app`, which hides the image's node-owned permissions. Next.js manages `next-env.d.ts` and needs to write it during startup.
- Added a dedicated named volume at `/app/next-env.d.ts`, which is initialized from the image copy where the file is owned by `node`. This preserves source hot reload while keeping the generated declaration writable without running the dev process as root.
- Added a structural regression check requiring this volume mount. BUG-004 remains open until the next Docker Compose smoke test passes.

## 2026-10-16 (WIB) — Defer Docker Compose to final integration

- Reviewed the latest smoke failure: the API stayed healthy but Next.js failed to open `/app/next-env.d.ts` under the broad frontend bind mount.
- Restored a valid Compose configuration and changed the development service to mount only `frontend/src` and `frontend/.storybook` read-only. The image's generated types, TypeScript config, package metadata, and build directory remain container-owned.
- The failed attempt to mount a named volume over the single `next-env.d.ts` file was discarded; it was not a valid single-file-volume fix.
- Changed GitHub Actions so the Docker Compose smoke job runs only on manual `workflow_dispatch`, after backend checks, frontend checks, and secret scanning pass. Push and pull-request CI continue checking those components without repeatedly failing on the deferred container issue.
- Docker validation remains intentionally open. Run the workflow manually after the feature set is implemented; do not mark the Docker blocker resolved until it passes.

## 2026-10-16 (WIB) — Phase 0 verification and Storybook foundation

- Added a dashboard-shell Storybook story so the existing Next.js + Vite Storybook configuration has a concrete component entry.
- Added backend tests for the /healthz alias and static safety contracts: default service ports stay on loopback; lab services stay on an internal network with no host-published ports; SNMP fixture records and scenario stay synthetic/declarative.
- Added mypy, a 70% backend coverage floor, pip-audit, and npm run build-storybook to regular CI.
- Consolidated Bash and PowerShell verification commands around scripts/verify_runner.py. Full verification records per-step logs and a Markdown report; it no longer runs Docker Compose.
- Docker remains a manual final-integration gate under ADR-006, not a passing test.
- Updated the working verification specification, traceability, lockfile history, and README ID so they match the repository's actual lockfiles and verification workflow.
- Latest CI for these additions is pending at time of commit. Fix any genuine static/type/audit/Storybook findings from actual logs; do not weaken checks.

### Next

- Inspect the regular CI run triggered by this commit and address failing checks.
- Once the full system's features and regular checks are stable, manually run the Docker Compose smoke test workflow. Keep Phase 0's overall gate open until that final integration and UI review evidence exists.

## 2026-10-16 (WIB) — Remove deprecated test client warning

- The latest regular CI run [38851053518](https://github.com/RizkiRamadhani561/NetPulse/actions/runs/38851053518) passed all configured non-container checks, including Ruff, mypy, seven backend tests, 100% coverage of the current API module, pip-audit, Next.js production build, Storybook build, npm audit, and Gitleaks. Docker was skipped by design.
- Pytest showed a Starlette deprecation warning caused by importing `fastapi.testclient.TestClient` with the current `httpx` extra. The official Starlette docs now prefer `httpx2` for that wrapper.
- Replaced the tiny health checks with `httpx.AsyncClient` + `ASGITransport`, requiring no additional dependency; pytest warnings are configured as errors. This should remove the warning rather than suppress it. CI must verify the change.
- Clarified in both READMEs that Compose runtime validation is deferred and has not been passed yet.

## 2026-10-16 (WIB) — Pin GitHub Actions by commit

- Pinned `actions/checkout`, `actions/setup-python`, `actions/setup-node`, and `gitleaks/gitleaks-action` to the exact full commit SHAs reported by the successful CI run [38851350669](https://github.com/RizkiRamadhani561/NetPulse/actions/runs/38851350669).
- The purpose is reproducible workflow inputs, not a change to runtime behavior. The new commit must run through CI again before the SHA-pinned state is called verified.

## 2026-10-16 (WIB) — Pin the Gitleaks CLI version

- Confirmed the SHA-pinned workflow passed in [run 38851574192](https://github.com/RizkiRamadhani561/NetPulse/actions/runs/38851574192).
- Its action was using CLI 8.24.3 by default. Set the supported `GITLEAKS_VERSION` environment variable to `8.30.1`, the current release found in official Gitleaks release notes, so the secret scanner version is explicit and aligned with the reviewed tooling.
- The new commit must pass secret scanning and the full regular CI again before being recorded as verified.

## 2026-10-16 (WIB) — Use the same quick verification entry point in CI

- The SHA-pinned workflow and explicit Gitleaks CLI version passed in [run 38851688869](https://github.com/RizkiRamadhani561/NetPulse/actions/runs/38851688869). Backend, frontend, Storybook, audit, and secret scanning passed; Compose remained intentionally skipped.
- Updated the foundation job to call `bash ./scripts/verify.sh --quick` instead of invoking the underlying structural checker directly. CI and local quick verification now go through the same documented entry point.
- The change triggers a final regular CI rerun; the reported phase status will use that run.

## 2026-10-16 (WIB) — Phase 0 checkpoint report

- The final regular CI run for this checkpoint is [38851788088](https://github.com/RizkiRamadhani561/NetPulse/actions/runs/38851788088), commit a60c209. All required jobs passed: shared quick verification, Ruff lint/format, mypy, 7 backend tests with warnings-as-errors, 100% coverage of the current API module, pip-audit, TypeScript, Next.js build, Storybook build, npm audit, and Gitleaks 8.30.1.
- The Gitleaks action and other CI actions are pinned by commit SHA; the Gitleaks CLI version is explicit.
- Added a tracked Phase 0 verification report at docs/ai/verification/2026-10-16-phase0.md, refreshed project state/traceability/bug log, and corrected CHANGELOG/README status.
- Foundation implementation is ready. Docker Compose and isolated lab runtime are intentionally deferred until the whole system is built, per the user's request. Browser/axe/keyboard review, local Windows full verification, and an independent reviewer result are not complete; no production sign-off is claimed.
- Await user's phase checkpoint approval before beginning Phase 1.

## 2026-10-16 (WIB) — Documentation checkpoint CI passed

- The checkpoint/report documentation commit [1b95aaf](https://github.com/RizkiRamadhani561/NetPulse/commit/1b95aaf1f84af43cc623986a7b1915405652c4c0) passed regular CI in [run 38852063602](https://github.com/RizkiRamadhani561/NetPulse/actions/runs/38852063602). Backend checks, frontend checks, and secret scanning succeeded; the Docker smoke job was skipped by design.
- Tightened the Phase 0 protocol wording to distinguish an implementation checkpoint from formal integration/release sign-off. Docker remains a mandatory project-wide final-integration gate, but is deferred until the full system is built as requested.
- The formal phase approval gate still requires the remaining UX/a11y and independent-review evidence (or an explicit, documented approval of any stated exception). This update does not claim those reviews happened.

## 2026-10-16 (WIB) — Final Phase 0 consistency review

- Checked the latest regular CI run [38852297612](https://github.com/RizkiRamadhani561/NetPulse/actions/runs/38852297612): foundation/backend, frontend build/audit, and secret scanning passed; Docker was skipped by design.
- Corrected stale research notes that still said dependency lockfiles had not been generated and Storybook compatibility was unverified. The current lockfiles are committed and locked installs plus the Storybook production build passed in CI.
- Refreshed the Phase 0 verification report, traceability evidence, and project state to point at the latest successful CI run.
- Remaining open gates are deliberately unchanged: Docker Compose and isolated SNMP lab runtime (deferred until final integration), browser/axe/keyboard/visual review, Windows full verification, and independent review. None is marked passed without evidence.

## 2026-10-16 (WIB) — Triple-check Phase 0 browser and CI contracts

- The PR check for Gitleaks failed with a 403 while the action queried `pulls/{number}/commits`. This is a GitHub token permission/configuration failure, not a Gitleaks secret finding. Added the minimum `pull-requests: read` permission and a static regression test for it.
- Added an actual Chromium pass for the production-built UI using pinned Playwright 1.64.1 and @axe-core/playwright 4.14.0. It checks locale switching, keyboard focus, desktop/mobile overflow, non-fabricated metric placeholders, WCAG 2/2.1/2.2 AA violations, console errors, and captures screenshots as an artifact.
- The test and report are pending the new CI results; no browser or accessibility pass is claimed until those results and screenshots are inspected.

## 2026-10-16 (WIB) — Add real API process and Windows wrapper checks

- Added `scripts/smoke_api.py`, which starts the actual Uvicorn process on a temporary loopback port and checks liveness, the documented not-ready response, and OpenAPI over HTTP without Docker. CI and the shared full verification runner both invoke it.
- Added a Windows-hosted quick verification job to exercise the PowerShell entry point on Windows, in addition to Linux verification.
- The CI run must confirm the new runtime smoke and Windows wrapper; don't count them as passed before it finishes.

## 2026-10-16 (WIB) — Expand Phase 0 static contracts and Windows smoke coverage

- The Windows CI run exposed a real cross-platform issue: the verifier printed status emojis using the legacy Windows console encoding. The verifier and its runner now explicitly configure UTF-8 output rather than dropping the status markers.
- Expanded quick verification to require every environment variable named in the master specification and its v2 extension; sensitive values must remain blank.
- Added regression tests for local specification-index links and full SHA pins on all GitHub Actions.
- Expanded Phase 0 traceability to include environment safety, CI contracts, documentation integrity, and the verification entry points in addition to OPS/LAB/UX.
- The Windows job now resolves locked backend dependencies and runs the same real API process smoke test on loopback after the PowerShell quick check.
- New fixes await CI; none are marked verified until the updated workflow reports a pass.

## 2026-10-16 17:25 (WIB) — Origin synchronization and Windows verification

- Resolved remote permissions via collaborator invitation.
- Synced and fast-forwarded local `main` with `origin/docs/phase0-closeout` up to `origin/main`.
- Ignored `frontend/*.tsbuildinfo` in `.gitignore`.
- Ran backend test suite: 14 tests passed in 0.59s (safety contracts, lab isolation, synthetic fixtures, health endpoints).
- Ran real API loopback smoke test (`scripts/smoke_api.py`): passed.
- Ran frontend typecheck: passed.
- Pushed updated `main` branch to GitHub remote `origin/main`.

## 2026-10-16 19:xx (WIB) — Phase 1 authorization and AUTH-01 checkpoint

- The operator explicitly approved continuation from the Phase 0 checkpoint and authorized Phase 1 work.
- Local boot verified `main` at `c92630f`, synchronized with `origin/main`; a pre-existing one-line whitespace deletion remains in `scripts/verify_project.py` and is not attributed to this checkpoint.
- `./scripts/verify.ps1 -Mode quick` passed with zero failures and warnings. Full verification stopped at its honest preflight because `uv` and `gitleaks` are absent from PATH; Docker CLI is also unavailable. No dependencies were installed.
- Added the AUTH-01 Given/When/Then mini-spec to traceability. Next: write failing setup API integration tests, then implement only the minimum persisted setup/admin foundation.

### AUTH-01 backend result

- Added SQLite persistence with Alembic migration `20261016_01`, users/settings models, an initial setup API, Argon2 password hashing, IANA timezone validation, and portable `tzdata` fallback for Windows.
- Added direct runtime dependencies `alembic==1.20.0`, `argon2-cffi==25.1.0`, and `tzdata==2026.5`; `backend/uv.lock` was regenerated by `uv lock` and verified with `uv sync --locked --extra dev`.
- Verification passed locally: migration upgrade/downgrade/upgrade; Uvicorn loopback smoke; pip-audit (no known vulnerabilities); Ruff; mypy; and 18 tests with 91.67% backend coverage. Docker, browser/a11y, Gitleaks, and full frontend verification remain unrun locally.
- AUTH-01 is only partially complete: its backend is verified, while its four-step browser wizard and optional integrations remain pending.

### AUTH-01 browser-check checkpoint

- Registered the existing production UI audit dependencies as locked frontend dev dependencies after reviewing their package provenance and licenses: Playwright 1.64.1 (Apache-2.0, Microsoft) and `@axe-core/playwright` 4.14.0 (MPL-2.0, Deque). `npm audit` reported 0 vulnerabilities at install time.
- Repaired the audit harness to resolve frontend-local dependencies, avoid a Windows shell wrapper, use Playwright browser contexts required by axe, and allow an explicit local Chromium executable. The prior failure was test-harness incompatibility, not an application violation.
- Node 24.22.0 typecheck and production build passed. The production-built unavailable-API setup state passed axe (0 violations), keyboard focus, and desktop/mobile overflow review. Screenshots and JSON report are at the local temp artifact directory; this is not yet a happy-path setup E2E pass.

### AUTH-02 session foundation

- Added the `sessions` migration (`20261016_02`) and a login endpoint. Session values are random, stored only as SHA-256 hashes, and delivered in an `HttpOnly; SameSite=Lax` cookie (the `Secure` flag is opt-in through `SECURE_COOKIES=true` for HTTPS deployments).
- Regression tests verify identical 401 bodies for unknown users and incorrect passwords, plus the cookie flags and redaction of the password. Backend Ruff, format, mypy, all 22 tests (92% coverage), and migration upgrade/downgrade/upgrade passed locally.
- AUTH-02 remains partial: no IP rate limit, failure lockout, login UI, or role enforcement is claimed yet.

### Local verification sweep

- `scripts/verify.ps1 -Mode quick` passed with zero failures and warnings. The full runner correctly stopped at preflight because `uv` and `gitleaks` are not installed on PATH; Docker CLI is also unavailable, so no Compose run was attempted.
- Direct available checks passed: Ruff, format, mypy, 22 backend tests with 92% coverage, actual Uvicorn loopback smoke, Node 24 TypeScript and Next production builds, Storybook build, `npm audit` (0 vulnerabilities), and the Playwright/axe production UI audit.
- Corrected the frontend README to say the committed lockfile is used with `npm ci`; it no longer claims reproducibility is pending.

### Setup wizard validation repair

- Operator logs showed repeated `POST /api/v1/setup` 422 responses. Root cause: the wizard's non-submit navigation could bypass the step-2 browser constraints, then submit empty or short credentials after those inputs were unmounted.
- The wizard now validates its retained state before moving past credentials and once more before POST, exposes a localized validation message for 422, and provides a password visibility control. Node 24 typecheck and production build passed.

### Dashboard styling repair — 2026-11-24

- Browser verification showed the dashboard React component rendered correctly, but its semantic classes (`app-shell`, `sidebar`, `metric-card`, `panel`, and related states) had no matching CSS in the loaded bundle. The result was an unstyled text-like page after successful login.
- Added the missing dashboard shell styles to `frontend/src/app/globals.css`: dark operations-console layout, navigation, metric cards, empty graph state, setup checklist, activity/version panels, focusable controls, and responsive breakpoints for tablet/mobile widths.
- Browser hot-reload verification confirmed the dashboard styles are now applied. Frontend typecheck and editor diagnostics passed; production build remains part of the final verification sweep.

### Remote UI integration merge — 2026-11-24

- The remote branch contained two UI integration commits that were ahead of the local branch. They were fetched and merged without force-push.
- Resolved documentation conflicts by preserving the local auth/session evidence and recording the remote dashboard visual-system decision separately as ADR-008.
- Preserved the local dashboard styling fix because it directly addresses the reported unstyled page; remote dashboard components, copy, workflow, and browser-audit updates were retained by the merge.

