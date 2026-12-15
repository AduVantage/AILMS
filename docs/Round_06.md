[Master PRD](Master.md) · [Baseline](Baseline.md) · Round 06 · v0.2

# Application ecosystem • discussion draft

**Discussion draft** · Desktop and local computing are established priorities. The following seven choices were proposed at the end of Round 05 and still need decisions.

## A learner or operator journey

A learner wants to use a local sales dataset to learn Power BI. A possible experience would limit access to the chosen window and dataset, offer guided actions, then evaluate a dashboard. Feasibility, privacy and supported software require review before promising this experience.

### Decisions already in force

The private course workspace, permission-controlled desktop guidance and local compute priority carry forward from Round 04. The application proposals below extend that scope. Each remains open until the owner records a decision.

## Questions to resolve

### R06-01 · Platform coverage

**Baseline** · DES-01

Consider web and Windows first, followed by macOS, Linux, Android, iOS and a browser extension. Describe supported activities individually instead of promising identical capabilities across platforms.

![R06-01 · Choose device → Check features → Offer equivalent → Resume work](figures/R06-01.svg)

[Editable Mermaid](figures/R06-01.mmd) · [Vector diagram](figures/R06-01.svg)

**Decision needed** · Would a mobile learner be able to read, revise and resume a desktop-only lab later without losing state?

### R06-02 · Teaching unfamiliar software

**Baseline** · WRK-05

Explore on-demand instruction when a reviewed course is unavailable. Label generated guidance and stop when the current interface cannot be recognized reliably.

![R06-02 · Identify application → Inspect support → Offer lesson → Verify result](figures/R06-02.svg)

[Editable Mermaid](figures/R06-02.mmd) · [Vector diagram](figures/R06-02.svg)

**Decision needed** · Which applications should qualify for controlled guidance, and which should receive explanation only?

### R06-03 · Instructor recording

**Baseline** · FAC-04

Consider converting a demonstration into screenshots, steps, checks and practice. Provide a review stage for personal data and third-party content.

![R06-03 · Select window → Capture steps → Review redactions → Create draft](figures/R06-03.svg)

[Editable Mermaid](figures/R06-03.mmd) · [Vector diagram](figures/R06-03.svg)

**Decision needed** · Who may record and who may publish? Can the recorder remove sensitive frames before processing?

### R06-04 · Learner-owned models

**Baseline** · DES-04 COM-02

Separate the cost of model inference from platform orchestration. The agreed paid-usage policy remains in effect until a pricing exception is approved.

![R06-04 · Select provider → Test connection → Disclose fees → Start tutoring](figures/R06-04.svg)

[Editable Mermaid](figures/R06-04.mmd) · [Vector diagram](figures/R06-04.svg)

**Decision needed** · Would a local model incur a per-use orchestration fee? What happens if it becomes unavailable?

### R06-05 · Floating assistant

**Baseline** · DES-03

Explore a user-invoked overlay for a selected region with an obvious capture indicator and a way to clear the selection.

![R06-05 · Invoke shortcut → Select region → Inspect context → Request help](figures/R06-05.svg)

[Editable Mermaid](figures/R06-05.mmd) · [Vector diagram](figures/R06-05.svg)

**Decision needed** · Should each invocation require a fresh selection? Which applications must be excluded?

### R06-06 · Offline course packages

**Baseline** · WRK-04

Define which lessons, validated labs and assessments can be downloaded. Label cloud dependencies, storage needs and expiry conditions.

![R06-06 · Check eligibility → Download package → Study offline → Reconcile edits](figures/R06-06.svg)

[Editable Mermaid](figures/R06-06.mmd) · [Vector diagram](figures/R06-06.svg)

**Decision needed** · Which graded attempts are valid offline and how should the system resolve conflicting submissions?

### R06-07 · Private knowledge workspace

**Baseline** · CAT-03

Explore a personal collection of documents, videos, notes, code and projects across multiple courses. Personal uploads already belong in scope. This proposal concerns a permanent cross-course collection.

![R06-07 · Add source → Organize material → Request teaching → Control sharing](figures/R06-07.svg)

[Editable Mermaid](figures/R06-07.mmd) · [Vector diagram](figures/R06-07.svg)

**Decision needed** · Should storage have a quota, and can a student remove a source and its derived material together?

## Open decisions

All seven items await product-owner decisions. Recording, platform order, offline breadth and local AI pricing are proposals.

[Back to master](Master.md)


## v0.3 · MVP scope addition

Responsive web is the proposed first delivery surface. This does not settle any of the seven outstanding decisions. External application guidance, recording and local-model charging still need explicit product approval.

| Prior item | MVP ID | Selected portion | Later or open |
|---|---|---|---|
| R06-01 · Platform coverage | M04 | Responsive web proposal | Native platform sequence open |
| R06-02 · Teaching unfamiliar software | M10 | Bounded in-course actions | External application guidance open |
| R06-03 · Instructor recording | M12 | Manual operator materials | Instructor recording open |
| R06-04 · Learner-owned models | M11 | Platform-managed routes | Local model pricing open |
| R06-05 · Floating assistant | M09 | Tutor drawer | Floating desktop invocation open |
| R06-06 · Offline course packages | M05 | Independent native playback, connected LMS | Offline package entitlement open |
| R06-07 · Private knowledge workspace | M04 | Course notes | Cross-course personal workspace open |

[Separate MVP PRD](MVP.md) · [Architecture](Architecture.md) · [Work packages](Delivery.md) · [Master](Master.md)
