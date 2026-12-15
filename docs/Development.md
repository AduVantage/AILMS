# Developer guide

## Run the Compose stack

From the repository root with Docker Compose v2, set a random database password in your shell. Use a fresh project-specific secret on first setup and keep it for the lifetime of the database volume.

```bash
export ACADEMY_DB_PASSWORD="$(openssl rand -hex 24)"
docker compose up --build
```

PowerShell with Python installed can set the same variable with `$env:ACADEMY_DB_PASSWORD = python -c "import secrets; print(secrets.token_hex(24))"`. Use the same Compose command. Open [the academy](http://127.0.0.1:3000). The database and API stay internal. The API applies migrations before accepting requests. `docker compose down` preserves the volume.

## Run without Docker

Use Python 3.13 and Node 22 in a development environment. From the root, activate a fresh virtual environment and run:

```bash
python -m pip install -r apps/api/requirements.txt
python -m alembic upgrade head
python -m apps.studio
python -m uvicorn apps.api.main:app --port 8000
```

In another shell:

```bash
cd apps/web
npm install
npm run check
npm run dev -- --hostname 127.0.0.1
```

The default database is a local SQLite file. Set DATABASE_URL before running migrations and the API to choose a different database. API_ORIGIN defaults to http://127.0.0.1:8000 and must be set before building Next.js. No AI credentials are required.

## Verify

Run the API tests from the repository root. Browser tests create a synthetic learner, so use a disposable development instance. Start the web app before running the browser check.

```bash
python -m unittest discover -s tests -v
python -m pip install playwright
python -m playwright install chromium
python tests/browser.py
```

The browser check covers registration, lesson navigation, interactive bounds, saving a note, resuming and retrying a graded exercise. API tests cover two independent learners, stale checkpoints, duplicate attempts and migration setup and teardown.

## Editorial workflow

Use an existing JSON document under content as a template. Keep drafts outside that directory. Run `python -m apps.studio path/to/draft.json` to validate it and review the source declarations. Increment revision when content changes. A human must verify rights, outcomes, mathematical answers, accessibility and all interactive bounds before moving a file into content. Files in that directory load at API startup and are available to all visitors. This preview has no automatic publication or AI generation.

The API omits private grading fields from its response. This public repository contains original demonstration answers. Never commit protected question banks, proprietary sources, user data or keys. Progress belongs to an account, lesson and revision. The current app displays only the active revision and retains earlier records. Use **Save progress** before leaving a lesson.

## Tutor pilot

Tutor access defaults to off. Set `TUTOR_PROVIDER=demo` in the Compose environment and run `docker compose up --build -d --wait`. Sign in, open a lesson and use the tutor below the notebook. Move the controls in Experiment to see how the scripted prompt changes. Demo mode uses no model. The browser test exercises this path when the same variable is exported to the test process.

Use disposable pilot accounts and synthetic data only. For either external adapter, first register the designated testers and set `TUTOR_LEARNER_IDS` to their comma-separated numeric IDs from the learners table. Recheck these IDs after database changes. Keep secrets outside Git and frontend builds.

| TUTOR_PROVIDER | Server configuration and limits |
|---|---|
| openmaic | Set OPENMAIC_URL to the private origin and OPENMAIC_AGENT_ID to a registered teacher on the [pinned build](Architecture.md). Use an isolated development owner with a local tool-capable model and no outbound network. The Python probe sends one quiz scene and optional last result to /api/chat/pi. It accepts completed text only and ignores tool actions. Owner binding, nested provider costs and live compatibility still require verification. |
| deepseek | Set DEEPSEEK_API_KEY and DEEPSEEK_MODEL to a funded test credential and compatible chat model. Only enable after approving provider costs. The API sends a single request with a 320 token output limit and records reported total tokens. There is no automatic failover. |

The payload contains the public lesson, step, control values, latest graded practice attempt for that learner and revision, and question. Notes and private grading data are excluded. Replies are stored as plain text and can echo the question. A new request UUID reserves one of five test credits per learner and provider. The database enforces unique dispatch slots. Completed requests can be replayed with the same UUID and body. Failures release the credit but count towards eight total dispatches. A process crash can leave a hold. Reconcile it against provider records before manual release. These limits apply over the lifetime of the test database. They do not cap upstream currency spend.

Run migrations through 002 before enabling the routes. To disable, restore off and recreate the API container. Keep the receipt table for reconciliation. The automated adapter tests use synthetic HTTP payloads. Require a separate real service trace before any production use.

## Scope and engineering rules

- Push tested changes directly to main during the initial build. Do not force-push. Keep a rollback commit available.
- Test accounts use password hashing and opaque sessions. Public deployment requires production identity, abuse controls, TLS, secure cookie settings, privacy review and operational support.
- The responsive web player uses approved native activity types. Arithmetic checks provide practice feedback only. A hint is recorded as self-reported assistance. No credentials are awarded.
- OpenMAIC authoring, independent tutor invocation, wallet grant propagation, signed packages and paid enrolments are outstanding. The live teaching gate still requires a real runtime trace. See the [architecture](Architecture.md) and [delivery plan](Delivery.md).
- Before adopting for production, freeze frontend dependency versions in a reviewed lockfile and reproduce the full Compose smoke test.
