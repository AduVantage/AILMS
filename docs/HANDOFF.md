# AduVantage engineering handoff

**15 December 2026 · Private alpha · Synthetic accounts and data only**

The platform supports an internal walkthrough from course editing through learner practice and review. Keep public enrolment, real payments and use by minors closed. The [commercial MVP](MVP.md) requires all release gates, including evidence from a live teaching runtime, reviewed academic coverage and payment reconciliation. The four pilots are short technical demonstrations. No production deployment or merchant integration is included.

## First hour for the receiving engineer

1. Clone [AduVantage/AILMS](https://github.com/AduVantage/AILMS) and record the checked-out SHA. The owner currently authorizes direct fast-forward commits to main. Never force-push. Check [Actions](https://github.com/AduVantage/AILMS/actions) for that exact commit.
2. On Windows 11 with Docker Desktop running Linux containers, use PowerShell at repository root. Python is used here to generate the initial secret. Preserve it in a private secret store and reuse it for an existing volume. Keep provider keys out of frontend builds, screenshots and commits.

```powershell
$env:ACADEMY_DB_PASSWORD = python -c "import secrets; print(secrets.token_hex(24))"
$env:TUTOR_PROVIDER = "demo"
docker compose up -d --build --wait
docker compose ps
Invoke-RestMethod http://127.0.0.1:3000/api/health
```

3. Open [the learner app](http://127.0.0.1:3000). Expect eight lessons in the base health response, four public previews and four course outlines. Use a fresh test account. Demo tutoring is scripted. Remove TUTOR_PROVIDER and recreate the API to disable it.
4. In **Python & SQL for Analytics**, open the preview. Run the starter, then enter `print(sum(amounts))`. Expect 40. Move Order A to 20 and expect 45. Save a bookmark and note. Reload and return through **My learning**. Enrol free and try `SELECT SUM(amount) FROM sales;` in the second lesson. The Python runtime is a Skulpt subset, and SQL uses transient SQLite. Neither accepts a package install.
5. In **O Level Physics**, submit a wrong answer, ask for simulated help and retry. Verify assisted status and the receipt. Enrol and open timed practice. A second start for the same account and revision returns the same deadline. Only final answers persist. A dispute is visible to the operator.
6. Stop with `docker compose down`. Keep the database volume. Do not use the volume removal option unless intentionally discarding all test records.

## Ownership and boundaries

| Area | Implementation | Responsibility |
|---|---|---|
| Learner app | apps/web/app/page.tsx, lab.tsx, review.tsx | Next.js, React, TypeScript. Server proxies /api. Use explicit Save progress before leaving. |
| Platform | apps/api/main.py, courses.py, content.py | FastAPI, opaque sessions, authenticated enrolment, public previews, gated lesson reads, grading and checkpoints |
| Storage | migrations/versions, apps/api/schema_v1 through schema_v4 | PostgreSQL in Compose. SQLite for local API testing. Migrations 001 accounts, 002 tutor turns, 003 enrolments, 004 mocks and test orders. |
| Teaching | apps/api/tutor.py, providers.py | Five test credits and eight dispatch slots per learner per provider. Responses are stored. Failures release the credit but consume a slot. Reconcile abandoned holds manually. |
| Authoring | apps/factory, apps/studio, resources | Separate workstation, SQLite snapshots, resource permissions, local suggestions and review workflow |
| Release | apps/api/releases.py, compose.releases.yaml | HMAC-verified package chain, no automatic installation. Keep packages private because they contain grading material. |
| Operations | apps/api/review.py, commerce.py, operator.py | Five-minute practice, disputes, simulated orders, access reversal and receipts |

The web runtime launches a disposable worker inside a sandboxed frame for each run. Changing inputs or resetting clears output. A five-second timeout and output limits constrain practice. Browser results are untrusted and cannot award credentials. The API stores code only with a saved checkpoint. The tutor gets lesson context, input values, latest practice result, optional lab status and the typed question. It does not receive the notebook or code field. Learners could include sensitive text in their own questions. Use synthetic data.

## Editorial handoff

Follow the [workstation setup](Development.md#private-course-factory) with Python 3.13 and the API dependencies. Run `python -m apps.factory.init` once on the private workstation, then `python -m apps.factory.server`. Open [Course Factory](http://127.0.0.1:8100). Keep the author, reviewer, publisher and release credentials separate. Back up the Factory home separately from the LMS database. The seed course collection initializes missing records only.

Author a new course from a template. Replace sample content, map permitted extracts and retain proof of rights. Link-only records cannot supply generated material. Validate with a reviewer who reproduces every answer. Publish the approved digest and download the package. Keep all intermediate versions together in the private release directory. Recreate the API using the release override. Verify the preview from an anonymous browser and enrolment from a second account.

To roll back, restore the last known complete release directory and compatible code, then recreate the API. Check health, catalogue, permissions and a saved attempt. Prior attempts remain stored. Only the current course release is playable and new revisions require re-enrolment. Do not change a bundled baseline beneath a signed chain. A shared HMAC key permits signing by anyone who possesses it.

## Pilot operations

By default courses are free. To test orders, set SANDBOX_COURSES to a comma-separated list such as analytics before starting a disposable stack with fresh accounts. An order is 100 synthetic units. The browser cannot mark it paid. Run only on the trusted operator host. Replace the placeholders with IDs from the pending queue.

```bash
docker compose exec api python -m apps.api.operator pending
docker compose exec api python -m apps.api.operator order ORDER_ID 100 paid
docker compose exec api python -m apps.api.operator order ORDER_ID 100 refunded
docker compose exec api python -m apps.api.operator resolve MOCK_ID "Reviewed the question and confirmed the rubric."
```

Use cancelled instead of paid for a pending cancellation. Refresh the learner view after settlement. Refunding revokes restricted access and retains attempts. Terminal orders cannot be repurchased in this pilot. Use the same sandbox configuration throughout a trial. Turning it off restores free enrolment. The pending queue contains private practice and complaint data. Never paste its output into a public issue.

Keep live services off until the operator approves the destination and budget. The [provider guide](Development.md#tutor-pilot) covers OPENMAIC_URL, OPENMAIC_AGENT_ID, DEEPSEEK_MODEL, DEEPSEEK_API_KEY and the learner ID allowlist. OpenMAIC is the preferred live teaching experiment. The alternative direct provider is selected explicitly. No automatic fallback. Local authoring uses FACTORY_LOCAL_MODEL on loopback port 8080. These are separate paths. No real inference cost, quality or compatibility claim follows from mocked responses.

## Verification and recovery

Use [Academy checks](https://github.com/AduVantage/AILMS/actions/workflows/checks.yml) as the commit-level record. A successful default run covers the following paths. It does not exercise the optional release mount with real secrets.

- Run `python -m unittest discover -s tests -v` and `python -m apps.studio` from the root. Unit tests use disposable databases and provider fixtures. Check the four resource maps and eight lesson digests.
- Use Python Playwright with Chromium. Set PYTHONPATH to the project root and run `python tests/factory_browser.py` for the three-role handoff. Run `python tests/browser.py` only against a disposable learner stack. It creates synthetic accounts and uses the demo tutor when the test process and stack both select demo.
- The Compose build checks TypeScript and builds the web client. Local development uses Node 22 and npm install under apps/web. The postinstall script copies the two runtime distributions and available licence files. Review third-party obligations, lock dependencies and verify offline builds before distribution.
- The CI-only recovery exercise sends 50 catalogue requests and restores a custom-format PostgreSQL dump into a fresh database. It compares counts for learners, attempts, enrolments, mocks and tutor turns. This is a smoke test. It does not measure sustained throughput, validate every record or cover five live tutor streams.
- For operator backups, run pg_dump inside the database container using a custom-format file and copy it to encrypted storage. Restore with pg_restore into a new database first. Check migrations, counts, representative checkpoints, orders and release digests before switching traffic. Independently back up the release chain, Factory SQLite database while stopped, credentials and source rights records. Never downgrade a live database to discard an error.

## Release decision and remaining work

| Requirements | Current evidence | Required before launch |
|---|---|---|
| M01–M03 | Search, course previews, account isolation, enrolment and simulated checkout | Production identity, age and guardian policy, merchant callbacks, real reconciliation, cancellation and repurchase policy |
| M04–M06 | Saved steps, bookmarks, worked examples, interactive diagrams and two coding labs | Accessibility audit, immutable assets, browser isolation review and low-end device testing |
| M07–M08 | Numeric practice, assistance labels, timed review and disputes | Fresh assessment bank, trusted help history, richer rubric, independent completion and reviewed corrections |
| M09–M11 | Mocked text teaching paths, bounded test grants, receipts, replay and outage handling | Live OpenMAIC owner binding, streamed visual actions, stale-event tests, nested spend accounting, prepaid wallet and merchant reconciliation |
| M12–M13 | Manual resources, validated coverage, local drafting adapter, role keys, reviewed signed release | Named reviewers, audited rights, production signing, independent QA, withdrawal and playable prior releases |
| M14–M15 | Account receipts, review queue and four two-lesson pilots | Cost and support dashboards, board-year-paper mapping, curriculum review and approved catalogues |

Use [Delivery](Delivery.md), [acceptance register](Acceptance.csv), [architecture](Architecture.md) and [master requirements](Master.md) as the detailed specification. The original planning CSV retains proposed tasks. Use this handoff and CI evidence to establish implementation status.

**First release-blocking experiment.** On an isolated operator host, pin the documented OpenMAIC revision and configure an approved local tool-capable model. Run two synthetic learners through different wrong answers on the same lesson. Verify isolation, interruption, cost attribution including child calls, rejected stale actions, visible teaching guidance and native fallback after service failure. Retain a redacted trace privately. Keep paid tutoring disabled if attribution fails.

**Commercial decision.** Require a separate sign-off for provider budget, learner privacy, course rights, merchant readiness and restore performance. Expand the reviewed catalogue towards 10–12 technology courses and six academic courses only after those checks. Do not market these pilots as full Cambridge syllabuses or accredited qualifications.
