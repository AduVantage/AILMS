# Engineering delivery plan

**Revision 1.0 · 15 December 2026 · Working plan for product and engineering**

Build the LMS and course production tools against a shared example. The first day’s output is an executable contract and a hand-built physics lesson. Delay bulk generation until the integration and review costs are known.

## 1 · Critical decisions and sequencing

![Parallel delivery work and release gates](figures/Delivery.svg)

| Gate | Evidence and decision | If it fails |
|---|---|---|
| G0 · Contract | W01. Author and player independently agree on valid and invalid fixtures. | Fix the schema before connecting generators. |
| G1 · Teaching boundary | W02–W05. Record whether the tutor can teach a foreign scene, whether every charge is attributable and which exports work independently. | Disable live calls or choose a bounded alternative for evaluation. Keep native playback moving. An export failure alone does not block native delivery. |
| G2 · Private alpha | W06–W12 and W15. Two learners, three reviewed modules, one manual source and one generated lesson. Synthetic funds only. | Correct evidence gaps. No bulk generation or real payments. |
| G3 · Commercial readiness | W13, W14, W16 and W17 plus G2. Reconcile a test payment and a failed tutor turn, restore data and check the advertised scope of every offer. | Hold the affected offer or feature. Keep private pilots available. |
| G4 · Release | W18. Product owner signs off each paid offer. Monitor first cohort, then release further titles individually. | Withdraw the affected release and communicate how learner progress will be preserved. |

W05 may run concurrently with W01. W02 and W03 start together after W01. W06 and W07 can proceed while tutor work is being assessed. W13 can use a successful W04 grant contract before final UI completion. A blocked dependency must produce a recorded alternative decision before the dependent path can be considered complete.

## 2 · Work packages

Effort below is estimated person-days for engineering and integration. It excludes curriculum authoring, full subject review, external approvals, merchant onboarding and delays. Roles are responsibility labels. A single developer can own more than one role.

**Total estimated effort · 49–86 person-days.** These are additive work estimates, not elapsed calendar time. Every work package is planned. No build status is implied.

### Proof

| ID and role | Assignment and scope | Depends on | Days | Evidence |
|---|---|---|---|---|
| W01 · Platform | Draft the package schema and manual Newton fixture · M05 M06 M13 | – | 2–3 | Valid package plus rejected malformed package, stable IDs, expected physics cases and golden render. |
| W02 · Platform | Run native lesson independently · M04 M05 | W01 | 2–4 | Fresh browser completes with all model routes and OpenMAIC blocked. Save request log and checkpoint. |
| W03 · AI | Adapt the native fixture into an OpenMAIC teaching session · M09 M10 | W01 | 3–6 | Two wrong-answer variants, streamed question, visual cue, stale-event rejection and annotated upstream patch size. |
| W04 · AI | Prove metering and identity across tool calls · M02 M10 M11 | W03 | 2–4 | Trace root and child usage under two synthetic accounts. Reject an unbound request. Demonstrate stop at ceiling. |
| W05 · Content | Test portable export of both existing classrooms · M05 M13 | – | 1–2 | Export archive and HTML, test clean offline replay, interaction, quiz, reimport and missing assets. Document native fallback. |

### Alpha

| ID and role | Assignment and scope | Depends on | Days | Evidence |
|---|---|---|---|---|
| W06 · Platform | Deploy account, role and release-aware storage foundation · M01 M02 M04 | W02 | 3–5 | Seeded staging, migrations, OIDC sessions, scoped entitlements, role denials and cross-browser recovery. |
| W07 · Content | Implement curated source intake and isolated drafting jobs · M12 | W01 | 3–5 | Rights register, source allowlist, per-course budget and one failed lesson regenerated independently. |
| W08 · Content | Build validation, review and release controls · M13 M15 | W06 W07 | 3–5 | Changed digest rejected, two releases published, withdrawal and rollback rehearsed with historical attempt intact. |
| W09 · Web | Build catalogue, preview, dashboard and lesson shell · M01 M04 M05 | W06 | 4–6 | Link to preview, restricted asset denial, keyboard navigation, accessible diagram alternative and device resumption. |
| W10 · Learning | Build three browser activities and result checks · M06 M07 | W02 W09 | 4–7 | UI recordings of all force pairs, invalid input, varied Python and SQL results. Verify reset and failure isolation. |
| W11 · Learning | Build attempts, timed quiz and revision views · M07 M08 M15 | W06 W10 | 3–5 | Server clock survives reload, duplicate submission yields one attempt, feedback and assisted labels verified. |
| W12 · AI | Integrate approved teaching path and outage controls · M09 M10 | W04 W09 W11 | 3–6 | Selected adapter passes two-account, interrupted-stream, consent, tool limits and provider outage tests. |
| W15 · Editorial | Review pilot modules and curriculum alignment · M06 M08 M12 M15 | W08 W10 W11 | 2–4 | Three complete acceptance journeys, reviewed worked solutions, coverage exceptions and cost per accepted lesson. |

### Beta

| ID and role | Assignment and scope | Depends on | Days | Evidence |
|---|---|---|---|---|
| W13 · Commerce | Implement credit ledger and usage reconciliation · M11 M14 | W04 W06 | 4–6 | Concurrent holds, late responses, cancellations, usage log reconciliation and correction receipts pass. |
| W14 · Commerce | Connect merchant checkout and entitlements · M02 M03 M11 | W06 W13 | 3–6 | Sandbox duplicate, invalid amount, delayed settlement, refund and access reversal scripts pass. |
| W16 · Operations | Build support, audit, privacy and guardian controls · M02 M14 M15 | W08 W12 W14 | 3–5 | Role checks, blocked processing for ineligible learner, report resolution and redacted review trail. |
| W17 · QA | Exercise production-like pilot and recovery · M01–M15 | W12 W13 W14 W15 W16 | 3–5 | Release test matrix, 50 readers plus 5 live streams, restore report, accessibility review and cost trace. |

### Catalogue

| ID and role | Assignment and scope | Depends on | Days | Evidence |
|---|---|---|---|---|
| W18 · Product | Authorize paid launch and stagger catalogue releases · M01 M03 M13 M14 M15 | W17 | 1–2 | Named approvals for every offered course, support roster, reviewed payment policy and documented rollback decision. |



## 3 · First engineering assignment

- Work on an isolated implementation branch. Keep the upstream checkout pinned to the reviewed SHA. Record the exact machine, dependency versions, and a reproducible startup procedure without credentials.
- Create apps/web, apps/api, services/teaching-adapter, workers/factory, packages/lesson-contract, fixtures/physics, tests/acceptance and docs/decisions. Start with the contract, reader and adapter harness. Add other components when their work item starts.
- Use two synthetic learners and a manually authored F = ma scene with stable IDs. Start with a local fake provider to verify plumbing. A fake response cannot pass the real teaching test. A real call uses an explicitly configured endpoint and test budget.
- Use two synthetic classroom fixtures and record their provenance. Test playback after blocking dependencies in the test environment only.
- Deliver a runnable demo, results by test ID, source links, redacted provider counts, screenshots, data migrations, release manifest, test commands and a short decision record. Mark unavailable tests BLOCKED or NOT RUN. A report of static code inspection cannot complete a runtime gate.

## 4 · Test matrix and required evidence

| Test | Requirements | What the reviewer must see |
|---|---|---|
| E01 | M01 M02 M03 | Preview reachable, private files denied, sandbox checkout succeeds once, duplicate callback ignored, refund recorded and policy applied. |
| E02 | M04 M05 | Clean learner browser with external inference disabled. Visit every scene, practice, reload and resume elsewhere. Model proxy sees zero requests. |
| E03 | M06 | Slider and display values from actual UI, including 0 and 50 N. Changed input produces new Python and SQL output. No formula-only pass. |
| E04 | M07 M08 | Assisted solution followed by independent variation. Duplicate response and clock change do not create a second pass or extend a mock. |
| E05 | M09 M10 | Manually constructed lesson, contextual distinction between wrong answers, one permitted visual cue, scene switch and rejected stale event. |
| E06 | M10 M11 | Tutor error before output, cancellation and a retry with child calls. Match request IDs to provider usage and one learner receipt. |
| E07 | M11 M14 | Parallel spend attempts exceed remaining balance. Verify cap, released holds, no duplicate charge and traceable support correction. |
| E08 | M12 M13 | Block unlicensed ingestion, generate only from approved sources, reject an altered release, reapprove, roll back, preserve saved attempt. |
| E09 | M02 M15 | Ineligible learner receives no external AI processing. Guardian cannot access another family. An incomplete syllabus blocks the full-course label. |
| E10 | M04 M13 M14 | Restore database and asset store in staging, verify digests, resume pinned lessons and reconcile balances against the pre-backup ledger. |
| E11 | M05 M09 M10 | Compare clean standalone playback, private tutor integration and native playback. List missing scene types and independent fallback by block. |
| E12 | M01–M15 | Capture performance percentiles and errors under the proposed load. Keyboard and narrow-screen review, support escalation, cost per completed lesson and signed release review. |

## 5 · Production economics and go-live decisions

Track input, cached input, output, reasoning where billed, retries, media, worker time and human review minutes for every accepted lesson. Divide the entire batch cost, including rejected attempts, by accepted lessons. Keep platform production costs out of the learner wallet.

For the live tutor, compare the same 20 de-identified synthetic teaching cases on permitted routes. Score factual accuracy, hint usefulness, visual action correctness, first-response time, subcall count and cost per successful turn. Retain sample sizes and failures. Provider names are candidates, not commitments. No permanent GPU rental or paid batch generation is assumed.

| Decision deadline | Owner | Interim default |
|---|---|---|
| Before W03 | Engineering and product | Test local or mocked routing first. Record a real-call budget before using paid inference. |
| Before W08 | Editorial lead | Human-approved, original or permitted content. Uncertain materials remain excluded. |
| Before W12 | Product and privacy lead | Synthetic adult profiles. No external processing of minors’ data until reviewed. |
| Before W14 | Commercial lead | Sandbox only. Select currency, merchant, access duration, refunds and credit-expiry terms. |
| Before W15 | Subject reviewers | Confirm exam series, paper routes, grading rules and competency standards. |
| Before W18 | Product owner | Confirm release titles, support availability, learner eligibility, recovery targets and reviewed per-course economics. |

## 6 · Definition of done

Each change includes its requirement ID, work ID, code review, reproducible tests, relevant UI evidence, migration and rollback instructions, and an update to the decision record if a contract changed. Distinguish measured values from targets. Retain prior content for enrolled students unless it must be withdrawn. The current delivery is a design package. No runtime acceptance test is claimed by this plan.
