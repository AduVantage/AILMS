# Implementation architecture

**Academy · Design 1.0 · 15 December 2026 · Proposed for engineering review**

The LMS owns the learning record. The private Course Factory supplies sealed instructional material. OpenMAIC has two independently replaceable integrations, one for authoring and one for live teaching. Start with a manual package and prove the teaching path before investing in an authoring pipeline or a fork.

## 1 · System boundaries

![Deployment and data flow](figures/Runtime.svg)

| Unit | Deployment and ownership | Deliberate limitation |
|---|---|---|
| Student and admin web | Next.js and TypeScript, one browser application with role-specific navigation. Native activities, KaTeX, SVG and a tutor panel. | No provider keys, answer keys or trusted wallet logic in the browser. |
| Academy API | FastAPI modular monolith. Modules for catalogue, access, learning, assessment, billing, tutoring and operations. PostgreSQL with migrations. | One transactional authority for balances and attempts. No direct writes from the authoring tool. |
| Worker | Same application image in a separate process. Durable PostgreSQL job table, claim leases, bounded retries, transactional outbox and dead-letter review. | Add a separate broker after queue latency or contention demonstrates a need. |
| Course Factory | Private operator workspace on a dedicated authoring workstation. Separate source vault, pinned OpenMAIC authoring instance and validation runner. | Export a reviewed candidate to a staging bucket using scoped write access. No inbound route from students or access to learner data. |
| Live teaching | Separately configured, private OpenMAIC service with a small TypeScript adapter pinned to the tested commit. Own isolated runtime database if required. | The student browser never calls its development server. No dependence on the private workstation for paid teaching. |
| AI gateway | Server-side OpenAI-compatible proxy with an internal request grant. Store provider request IDs, sanitized usage, route and cost. | Authoring and learner budgets are separate. Reject unrecognized billable paths. |
| Storage | PostgreSQL, private S3-compatible objects, isolated activity origin and short-lived authorized asset access. | Public previews have their own allowlist. Reviewed answer keys and rights evidence stay outside learner files. |

**Deployment proposal.** Run Docker Compose locally and on a small pilot host behind a TLS reverse proxy. Keep database, workers, OpenMAIC and gateway internal. Scale active tutor processes separately if profiling shows memory pressure. Use an established OIDC identity provider and validate server sessions. Start with one merchant adapter and sandbox callbacks. No cluster, persistent GPU rental or vector database is required for the initial proof.

## 2 · Repository evidence and the integration decision

The current design targets [THU-MAIC/OpenMAIC at 369324c](https://github.com/THU-MAIC/OpenMAIC/tree/369324ce14bff7aa48adfd15cb65eb6a2fcf8927). Revalidate adapters on every proposed upstream upgrade.

| Source or observation | What it establishes | What still needs proof |
|---|---|---|
| [Chat route](https://github.com/THU-MAIC/OpenMAIC/blob/369324ce14bff7aa48adfd15cb65eb6a2fcf8927/app/api/chat/pi/route.ts#L54-L179) and [request type](https://github.com/THU-MAIC/OpenMAIC/blob/369324ce14bff7aa48adfd15cb65eb6a2fcf8927/lib/types/chat.ts#L344-L417) | The internal route resolves an owner, checks application state and selects a tool-capable model. It accepts scene data, history and optional learner context. | A valid conversion from a hand-authored package and working owner binding outside the native UI. This is an internal interface. |
| [Director loop](https://github.com/THU-MAIC/OpenMAIC/blob/369324ce14bff7aa48adfd15cb65eb6a2fcf8927/lib/chat/pi/director-loop.ts) and [read-scene tool](https://github.com/THU-MAIC/OpenMAIC/blob/369324ce14bff7aa48adfd15cb65eb6a2fcf8927/lib/chat/pi/tools/read-scene.ts#L94-L108) | The director can delegate and use quiz evidence for a matching scene. | A permitted action can be rendered independently. User profile fields do not establish automatic mastery adaptation. |
| [Streaming adapter](https://github.com/THU-MAIC/OpenMAIC/blob/369324ce14bff7aa48adfd15cb65eb6a2fcf8927/lib/agent/runtime/stream-fn.ts#L479) and [provider example](https://github.com/THU-MAIC/OpenMAIC/blob/369324ce14bff7aa48adfd15cb65eb6a2fcf8927/openmaic.example.yml#L88-L95) | A custom endpoint is a plausible integration point. | Per-turn attribution across director, children, retries and cancellation. A shared provider credential alone cannot identify the payer. |
| Returned investigation T01–T09 | One optimized local run completed seven scenes in 1,601.8 seconds. 284 upstream ownership tests passed. Formula checks were extracted from widgets. | Standalone export and version portability were untested. A connection count cannot confirm zero inference. Two real account sessions and an interactive SDK client were not demonstrated. |

**Decision rule.** Prioritize the live tutor bridge. In parallel verify export portability. If the bridge works, keep a pinned adapter with regression fixtures. If it requires a small, supportable change, isolate the patch and test it on upgrades. If identity, tool routing or spend attribution fails, keep OpenMAIC authoring and use a restricted direct tutor behind the same interface for evaluation. The substitute must pass the same payment and grounding tests. If neither passes, keep live help disabled, continue native playback trials and report the release shortfall.

## 3 · Versioned lesson boundary

A producer submits a candidate. The academy verifies declared hashes, schema version, references, asset type, accessibility, engine compatibility, executable tests and reviewer sign-off. Acceptance creates an immutable release record. The logical course pointer can move. Historical attempts always retain their original release ID.

![Course production and release lifecycle](figures/Publish.svg)

Illustrative contract excerpt for a manual fixture. The first implementation task defines the complete JSON Schema, validators and sample bundle.

~~~json
{
  "schema": "academy.lesson/1",
  "courseId": "physics-5054",
  "lessonId": "forces-01",
  "revision": 2,
  "objectiveIds": ["motion.calculate-acceleration"],
  "blocks": [
    {"id":"explain","kind":"markdown","src":"content/force.md"},
    {"id":"cart","kind":"widget","runtime":"cart-v1","src":"labs/cart.json"},
    {"id":"check","kind":"question","itemRef":"q-motion-07"}
  ],
  "tutor": {"allowedTargets":["cart","check"],"hintsRef":"help/force.json"}
}
~~~

| File group | Audience and rule |
|---|---|
| Manifest, block tree, sanitized text, media, task prompts, approved help, accessibility alternatives | Learner-visible according to entitlements. Every file is listed with MIME, bytes and digest in a signed release manifest. |
| Native source and optional OpenMAIC archive, HTML and scene mapping | Retain privately for regeneration. Extract only approved content for delivery. An exported player is optional and tested on an isolated origin before use. |
| Source rights, editorial checks, test results, rubrics and protected solutions | Operator and evaluator access only. Never forward a complete export or solution key to the tutor or student. |
| Migration map | Match stable objective and activity IDs across revisions. Require review when skill, answer, runtime or rubric changes. Keep old evidence and record the learner’s choice. |

**Authoring workflow.** The curator records source, owner, permission, attribution, expiry and intended outcome. Link-only entries remain links. Only allowed extracts enter generation. Enforce a source list and disable unsanctioned web search. A job key combines course, lesson, source digest, prompt version, model configuration and schema. Retrying an identical job resumes or reuses a validated result. An explicit rerun produces a fresh draft. The reviewer can reject one component. Do not give an authoring worker the ability to publish directly.

## 4 · Live teaching contract

![One paid turn with failure paths](figures/Tutor.svg)

1. The browser sends a lesson release, block ID, question, selected reference, attempt ID and consent revision. The API derives the account and enrolment. It rechecks the active release and allowed aids. The client cannot select arbitrary agents, provider URLs, scene bodies or wallet owners.
2. Reconstruct the current scene from the approved package. Pass a thin outline, appropriate prior messages, a sanitized pseudonym, allowed learning preferences, the current submitted answer and permitted feedback. Only include simulation values checked against the activity schema. Exclude private sources, unrelated history, protected solutions and student contact details.
3. Translate stable IDs to a versioned OpenMAIC stage, scene and element map. Generate the minimum valid native objects using the pinned upstream types. Include required visible classroom state and teacher configuration. Supply scene-matched quiz results only after submission. Do not assume a profile bio injects mastery. Test the actual prompt and add a bounded teaching summary where needed.
4. The private adapter invokes the pinned chat route under an authenticated scoped runtime identity. Consume its stream and translate into our own events. First allow text, a highlight of an approved element, a bounded declarative whiteboard drawing and handoff. Ignore unsupported actions and show a text fallback. No model-generated script runs in the parent application.
5. The client discards stale events by release, scene, turn and sequence. Save permitted messages and assistance level in the LMS. On interruption, reconnect to the existing turn and replay stored events instead of starting a new inference. Never let a tutor update a grade.
6. Demonstrate the same independent application with two different answers. Include a follow-up question, scene change, refusal of a stale action and failure of the model provider. Record requests, costs and event counts using synthetic content.

### Billing and route control

- Give each paid turn a unique ID, idempotency key, rate-card snapshot and maximum spend. In one database transaction check balance and all relevant caps, create a hold and record the turn. Use integer minor units or fixed-point credits with explicit rounding. A free replay has no path to a paid grant.
- Propagate a signed, expiring grant from the server to every billable child call. Prove propagation through the pinned OpenMAIC runtime. If required, patch the transport in a small isolated adapter. Limit model selection, prompt size, output, wall time and number of subcalls. Reserve worst-case units before each upstream call. Refuse a call that could exceed the remaining hold.
- Keep authoring and live teaching under separate provider credentials or projects. Use DeepSeek as an initial benchmark candidate and OpenRouter for approved comparison routes. RunPod and local inference remain optional. Pin models, benchmark quality and record rates. A change of data destination needs an allowed policy and budget. Disable media, web tools and direct provider egress until each path has metering.
- Settle confirmed provider usage once per unique call, then debit the learner at the quoted retail terms and release unused credit. On ambiguous provider completion, reconcile against the request ID before retry. If usage cannot be verified within the support window, release the learner hold and record unresolved platform cost. No automatic fallback after partial streams. Record refunds as compensating entries.

## 5 · Persistence and trust

![Durable relationships for one learning attempt](figures/Records.svg)

| Records | Invariant |
|---|---|
| Account, role, guardian grant, enrolment | Scope access by authenticated account, course, active entitlement and current policy. Separate guardian visibility from consent to external processing. |
| Course, release, lesson, activity, objective, source grant | Drafts are editable. A released manifest digest and object keys are immutable. A withdrawal blocks fresh delivery and triggers notice. |
| Checkpoint, note, attempt, response, evidence | One latest checkpoint per enrolment and activity with optimistic revision control. Attempts and corrections are append-only. A stale write returns a conflict. |
| Tutor session, turn, event, model call | Bind every session to one learner, enrolment and release. Unique turn key per account and unique event sequence per turn. Redact detail in telemetry. |
| Order, payment event, account ledger, hold, adjustment | Deduplicate provider events by provider and event ID. Validate amount, currency and merchant reference. Reversals preserve history. |
| Job, approval, audit event, outbox | Approval includes the verified digest. A single committed publication schedules cache invalidation. Idempotent consumers recover after a crash. |

Use a separate activity origin with restricted browser capabilities and no LMS credentials. Validate the sender, channel, message shape, allowed event and bounds. A widget event is telemetry. For consequential credit, recompute trusted results or require an independently graded task. Keep Python and SQL practice in constrained browser workers with time limits and reset. Do not execute arbitrary student code inside the API. Defer privileged hosted labs to a separate isolation review.

## 6 · Proposed public API surface

| Operation | Contract and error handling |
|---|---|
| GET /v1/catalogue and GET /v1/lessons/{release}/{id} | Return preview or entitled manifest with short-lived asset references. Deny revoked or unauthorized access. |
| PUT /v1/checkpoints/{activity} | Include explicit enrolment, release and expected revision. On conflict show both positions and preserve unsent edits. |
| POST /v1/attempts | Immutable submission ID, activity, release and response. Evaluate on the server. Repeat requests return the original receipt. |
| POST /v1/tutor/quotes and POST /v1/tutor/turns | Quote binds scope, price and expiry. Create a grant only with consent, adequate balance and permitted mode. Return turn ID or a reason without inference. |
| GET /v1/tutor/turns/{id}/events and POST /v1/tutor/turns/{id}/cancel | Authorized server-sent events with resumable sequence. Cancellation stops further dispatch and reconciles existing calls. |
| POST /v1/orders and POST /v1/payments/{provider}/events | Server sets the price. Check signed events, reconcile order state, avoid duplicate grants and quarantine unexpected amounts. |
| POST /v1/admin/candidates, /approvals, /releases and /withdrawals under /v1/admin | Separate author, reviewer and publisher permissions. Missing coverage or a changed digest blocks the release. |

## 7 · Operational readiness

Use development, staging and pilot environments with separate secrets and data. CI validates schemas, migrations, negative access cases, recorded upstream responses and the native player with external calls blocked. Pin upstream dependency versions and re-run all fixtures before changing them. Test private backups and restore to a clean environment, including object digests, ledger reconciliation and unfinished jobs. Record actual recovery time and loss window before launch.

Observe request IDs, completion rates, grading discrepancies, queue age, provider tokens, turn spend, failover, unresolved holds and p95 latency. Avoid prompt bodies in default logs. Assign incident owners, retention periods and escalation limits before accepting paying learners. A tutor kill switch preserves ordinary learning. Restore a failed release through the catalogue pointer while keeping original evidence. A payment incident pauses checkout and reconciles orders before reopening.
