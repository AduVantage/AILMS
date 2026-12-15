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

1. Prepare a course outline under `content/courses` with ordered modules. Reference every lesson exactly once by ID and revision. Mark only the first lesson as a preview.
2. Collect resources in a matching course pack under `resources`. Map each extract to lesson IDs. For external material record provenance in the reference field. Link-only records must have no extract and never count toward coverage. Use only original or redistributable examples in this public repository. The resource directory stays outside the API image.
3. Run `python -m apps.studio --plan analytics` to produce lesson briefs from the current outline, goals and reusable extracts. Use `--resources path/to/packs` for a separate local source directory. This first implementation requires lesson templates. It performs no web discovery, model calls or automatic publication.
4. Keep drafts outside content. Run `python -m apps.studio path/to/draft.json` to validate a single draft. Increment lesson and course revisions for changes. A human must verify rights, outcomes, mathematical answers, accessibility and interactive bounds. After updating the local release set, run `python -m apps.studio` before committing. This checks the source declarations for every lesson. It cannot establish factual accuracy or legal permission.

## Pilot enrolment

Migration 003 adds account-specific course enrolments. The outline is public. GET /api/catalogue returns preview lessons only. PUT /api/courses/{course}/enrol/{revision} grants the signed-in test account access to that revision without a payment. Repeated calls are safe. Lesson retrieval, checkpoints, grading and tutor requests enforce course access in the API. My learning includes enrolled courses and previews with saved work. Any correct practice submission counts as a pass and a correct unassisted submission takes precedence. Assistance remains self-reported for practice.

Each subject has one active release. Changing the course revision requires fresh enrolment. Prior records remain in the database. Retaining playable earlier releases, withdrawal, payment verification and reviewed migration are outstanding. Do not use this flow for commercial access.

The API omits private grading fields from its response. This public repository contains original demonstration answers. Never commit protected question banks, proprietary sources, user data or keys. Progress belongs to an account, lesson and revision. The current app displays only the active revision and retains earlier records. Use **Save progress** before leaving a lesson.

## Private Course Factory

Run from the repository root with the API Python dependencies installed. Keep the workstation on loopback. The learner Compose stack does not include the editor.

```bash
python -m apps.factory.init
python -m apps.factory.server
```

Initialize once. The default private directory is `.factory`. Set FACTORY_HOME before both commands to place it elsewhere. Back up the SQLite database and key files securely together. Restrict directory permissions to the workstation operator. The pilot assumes a trusted workstation and uses separate bearer keys for roles. It does not establish individual identities. Never share the release key with browser users or commit private files.

1. At [Course Factory](http://127.0.0.1:8100), use the contents of the author key file. Select a course or use **Create from template** after opening one. Replace the copied material before submission. Edit the ordered curriculum using the advanced JSON panel. Keep lesson IDs unique across courses. Only the first lesson is a preview. The server computes revisions and rejects removal of released lessons.
2. Add permitted text or Markdown extracts of up to 4,000 characters. Shared sources affect every lesson listed on the source. Record rights evidence in the reference field. Link-only entries cannot supply extracts. Saving validates the mapping. Advanced JSON must include matching private source declarations. The database snapshots each save. A returned draft needs a new save before resubmission.
3. Optionally set FACTORY_LOCAL_MODEL before starting the server for a trusted local OpenAI-compatible model at 127.0.0.1 port 8080 with JSON output. Use **Suggest revision** on a saved lesson. Only its mapped extracts, goal, formula and activity context are sent. The proposal updates title, goal, explanation and lab instructions after confirmation. Review the exercise, answer and source alignment manually. Successful proposals are cached by draft digest, lesson index, prompt revision and model. No hosted provider is enabled.
4. Submit with a note. Sign out. A reviewer uses the reviewer key to inspect all lessons and source rights, check the answers, then approve or return the draft. A publisher uses the publisher key to return or publish the approved version. Download the signed JSON from revision history. It contains server-side grading data. Store it privately. Publication here creates an export and leaves running learner services untouched.
5. Stage only verified publisher exports in a dedicated directory. Include the full chain from the bundled baseline for each updated course. Set ACADEMY_RELEASE_DIR to its absolute path and ACADEMY_RELEASE_KEY to the contents of the release key file in the API environment. Restart the API. For Compose use the override below with the host path in ACADEMY_RELEASE_DIR. Preserve all previous files. A duplicate, altered or missing intermediate revision prevents startup. Check the catalogue after restart. To roll back, restore the previous directory snapshot and recreate the API.

```bash
docker compose -f compose.yaml -f compose.releases.yaml up -d --build --wait
```

The pilot uses a shared HMAC secret. Anyone with that secret can sign releases. Maintain custody of the deployment directory since removing the latest file can roll back a course. Changes to bundled course files require reconciling the workstation baseline before further publication. Only the latest course version is playable. Existing learners need fresh enrolment after a release. Earlier submissions stay in the database. Production still needs named identities, independent signing infrastructure, withdrawal controls and historical playback.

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
