# Academy MVP

**Standalone product requirements · 1.0 · 15 December 2026 · Proposed release contract**

A learner previews an interactive concept, enrols, completes a practical task and resumes on a second device. They can buy a hint about their actual mistake. A course editor can replace a faulty exercise without erasing anyone’s work. These are the two journeys the first commercial release must demonstrate.

## 1 · Release boundary

| Milestone | What is usable | Exit evidence |
|---|---|---|
| Integration proof | One manually built Newton’s law lesson, two synthetic learners, one real tutor integration attempt | Recorded native replay with inference blocked, an annotated tutor trace and a version-change test |
| Private alpha | Physics, Python and mathematics modules with original exercises, a curated source collection and author review | Each module has at least one complete teaching, practice and assessment sequence. Independent reviewer reproduces the answer. |
| Paid MVP | Proposed first offer of Python and Data Analytics plus O Level Physics and AS/A Level Mathematics where appropriate approvals are complete | Every listed product has reviewed coverage of its advertised scope, working payment and support, accessible preview and a capped tutor. Incomplete modules are labelled pilots. |
| Catalogue completion | 10–12 professional courses and six academic courses | Publish only courses whose coverage matrix, labs, assessments, rights and operating costs have passed review. |

The four-title launch is a proposal. A pilot lesson does not count as a finished subject. If school enrolment is not yet approved, offer eligible adult technical courses first and hold the school track in private review.

![Proposed catalogue allocation](figures/Catalogue.svg)

## 2 · Who uses it

| Role | May do | Must not do |
|---|---|---|
| Visitor | Search, compare, read a marked preview | Open paid assets by guessing an address or start unpriced inference |
| Learner | Study entitled content, manage own notes, pay for help, view results | Change grading keys, another learner’s state or released content |
| Guardian where applicable | Approve agreed spending limits and inspect authorized progress | Receive unrestricted private chats or unrelated records |
| Curator and author | Supply sources, edit drafts, run budgeted production jobs | Access learner conversations as production input |
| Reviewer and publisher | Inspect evidence, approve a precise revision, release or withdraw | Bypass a failed required check without an auditable resolution |
| Operator | Reconcile payments, inspect failures and manage access under assigned privileges | Edit grades, access private material or spend funds through unrestricted admin controls |

## 3 · Acceptance demonstration

**O Level Physics · Newton’s second law.** A learner selects a 2 kg cart and applies 10 N. They enter 20 m/s². The activity marks this as incorrect and saves the attempt. The free explanation asks what should happen when mass doubles at fixed force. The learner can adjust the controls and try again without using AI.

If they ask the tutor, show a maximum fee and what will be shared. After approval, pass the current diagram, values, units and submitted answer. The tutor asks whether the learner multiplied or divided and highlights the mass term. It must never receive an unpublished answer key. The learner dismisses it and independently solves 20 N on 5 kg. Keep the first attempt, assistance and later result separately. A second learner sees their own untouched activity.

![A learner chooses between prepared feedback and paid teaching](figures/Learner.svg)

**Operator journey.** A reviewer notices that the force control only reaches 20 N. A curator corrects the draft and records the reason. Publication is blocked until the interface reaches both 0 N and 50 N. After approval, a new learner receives revision 2. An enrolled student keeps revision 1 unless a release is withdrawn or a reviewed migration is accepted.

## 4 · Functional requirements and pass conditions

The following IDs are stable across the release plan and test register. Each row sets a minimum acceptance check. Suggested thresholds may change after pilot measurement.

### Find, buy and resume

| ID | Requirement | Pass condition |
|---|---|---|
| M01 | Browse a responsive catalogue by role, subject, level or syllabus. Show objectives, prerequisites, required equipment, teaching language, version, price, included practice and optional AI charges. | A signed-out visitor opens one marked preview and sees a clear enrolment action on the next restricted activity. A direct request for restricted content is denied. |
| M02 | Provide accounts, course-specific entitlements, learner dashboard and scoped operator roles. Apply age and guardian policies before enabling restricted features. | Two separate accounts complete different parts of the same course. Sign in from a clean browser and recover only the correct progress. |
| M03 | Launch with single-course purchases and prepaid tutor credits. Keep order history, payment status, refunds and credit adjustments. Use a test processor during alpha. | A duplicate payment callback grants exactly one entitlement. Cancellation grants none. A refunded course follows its disclosed access policy and preserves historical attempts. |
| M04 | Provide an outline, reading canvas, simulation or lab, notes, bookmarks, next action and optional tutor drawer. Preserve the objective across modes. | After closing during practice, reopen at the correct step. Switching devices recovers saved notes and the last acknowledged checkpoint. Display unsaved changes when offline. |

### Learn and demonstrate

| ID | Requirement | Pass condition |
|---|---|---|
| M05 | Render a structured lesson with worked explanations, SVG, accessible formulas, a guided step, a fresh exercise, feedback and a summary. Include a text alternative to motion. | Complete the full native lesson with OpenMAIC, model endpoints and the production worker unavailable. No student inference charge or provider request occurs. |
| M06 | Offer browser exercises for Python, SQL and a validated interactive physics model. Show runtime limitations. Keep experiments resettable and isolated. | Run changed Python input and check actual output. Query a small dataset. Through the physics UI verify (10,2), (20,5), (50,10), (0,8) give 5, 4, 5, 0 m/s². Reject nonpositive mass with an explanation. |
| M07 | Preserve every submitted attempt, objective, version, score, rubric and help level. Distinguish lesson completion, assisted practice and independent assessment. | Asking for a complete solution creates an assisted attempt. A fresh equivalent question can earn independent credit. Reloading or duplicate submission cannot improve a score. |
| M08 | Provide practice quizzes, topic results, timed mock mode, review explanations, revision recommendations and a completion record. Store protected grading rules on the server. | An interrupted mock retains its original deadline. A stale browser cannot extend it. A challenge records the learner’s dispute and reviewer decision. No exam-board accreditation is implied. |

### Teach on request and charge fairly

| ID | Requirement | Pass condition |
|---|---|---|
| M09 | Offer a scoped tutor on eligible activities. Explain, simplify, ask a guiding question, point to a diagram or explain a submitted answer. Default to text and SVG. | The tutor adapts to two different submitted answers on the same scene, identifies the correct element and references the released lesson. Switching learner or version clears incompatible context. |
| M10 | Test OpenMAIC as the first live teaching engine. Require an independent client, a tool-capable model route and a restricted action vocabulary. Advanced discussion is opt-in. | From a manually authored lesson, receive a streamed explanation and render one validated visual action. Reject stale or unknown actions. A service outage leaves the lesson usable and offers prepared help. |
| M11 | Require a quoted maximum or explicit bounded grant, prepaid balance, session ceiling and receipts. Record production costs separately. Replaying existing explanations is included. | With 3 credits remaining, two simultaneous 2-credit requests cannot both start. One question involving several agents never exceeds its approved ceiling. A retry cannot charge twice. A failed turn with no usable result is released or credited under the proposed pilot policy. |

### Produce, approve and operate

| ID | Requirement | Pass condition |
|---|---|---|
| M12 | Start with human-curated per-course sources, rights and a coverage map. Permit manual content creation and optional AI drafting. Highlight unsupported claims or missing source coverage. | Upload an operator-selected collection, exclude one link-only item from ingestion and replace one failed lesson while all approved siblings remain unchanged. No automatic web discovery occurs. |
| M13 | Validate package structure, source permissions, accuracy, accessible alternatives, runnable exercises and grading. Require human sign-off on the digest before release. | Modify one asset after approval. The altered release is rejected. Republish a corrected version and demonstrate withdrawal, rollback and student history retention. |
| M14 | Provide dashboards for drafts, quality issues, progress, tutor usage, provider expenditure and refunds. Give learners a help and reporting path. | Trace a complaint from course revision and attempt to review outcome or billing correction using IDs without exposing other learners’ conversations. |
| M15 | Bind each academic offering to a board, subject, examination year and paper route. Support original questions, verified rights and reviewed marking. | A reviewer sees outcomes lacking examples, practice or assessment. Missing coverage blocks a full-course claim. Missing age or provider approval disables external tutoring for affected learners. |

## 5 · Initial course inventory

The 12 technical titles below are proposed production slots. Wave order prioritizes reusable labs. The two most infrastructure-dependent courses may follow the first ten. Any changes to titles or the four-course paid beta require a catalogue decision.

| Wave | Technical courses | Academic courses |
|---|---|---|
| 1 | Python Programming, Data Analytics with AI | O Level Physics 5054, AS/A Level Mathematics 9709 |
| 2 | SQL and Database Engineering, DevOps Engineering, Generative AI and Agent Development | O Level Mathematics D 4024, O Level Computer Science 2210 |
| 3 | Excel and Power BI, Full-Stack Web Development, AWS Cloud Engineering, AI and Machine Learning Engineering, Data Engineering, Cybersecurity Fundamentals, AI Automation with n8n | AS/A Level Physics 9702, AS/A Level Computer Science 9618 |

Cambridge is the working assumption. Confirm exam sessions, options, syllabus revisions, asset permissions and practical requirements per course before marketing. Break AS and A2 pathways out within each advanced subject. A simulation’s limitations must be visible wherever a real practical is required.

## 6 · What remains in the full product

The master PRD retains autonomous market discovery, student-defined programmes, advanced adaptive graphs, a lifelong passport, collaboration, screen control, desktop and native mobile apps, personal playgrounds, generated-on-demand simulators, voice and avatars, live human instruction as an open option, AI handwriting review, complete offline synchronization, subscriptions and enterprise options. The MVP supports responsive web, curated publication and narrow classroom interactions. Future features must not be advertised as available.

## 7 · Release review

- **Required** — all applicable M01–M15 tests pass for the release. No unresolved wrong reference answers, cross-account disclosure, duplicate charges or unreviewed content. Withhold a failing course or feature. Do not relabel a reduced release as the full MVP.
- **Proposed pilot targets** — 50 concurrent readers and 5 concurrent tutor streams. On a recorded test network, p95 lesson usability under 3 seconds for a cached small lesson, p95 first visible tutor text under 8 seconds, and acknowledged checkpoint writes under 1 second. Report slow and failed requests separately. These are targets, not measurements.
- **Measure value** — among learners starting a module, report how many pass an unseen task within 30 days. Track pre/post improvement, hint use, reported content errors, active learning cost, refund rates and time to approve each lesson. Preserve denominators and separate assisted results.
- **Decisions before collecting money** — merchant and currency, payment provider, adult and minor eligibility, guardian workflow, refund rules, external processing permissions, credit pricing and support ownership. Use sandbox transactions and synthetic identities until these decisions are resolved.
