[Master PRD](Master.md) · [Baseline](Baseline.md) · Round 03 · v0.2

# Course Factory and resource curation

**Agreed direction** · An operator can start with a single goal or an optional curated resource list and review a complete, testable course before publication.

## A learner or operator journey

An operator asks for beginner DevOps with three capstones and inexpensive labs. The factory estimates workload, identifies missing sources and builds a runnable draft. A reviewer rejects one broken lab. Repairing it reruns affected checks without discarding approved lessons.

### A release must carry evidence

| Review | Evidence | Failure response |
|---|---|---|
| Curriculum | Outcomes mapped to prerequisites and tasks | Repair missing links |
| Instruction | Worked examples and alternate explanations | Send affected component for revision |
| Sources | Attribution and recorded permissions | Exclude unapproved material |
| Runtime | Setup and reference solution results | Block affected release |
| Economics | Per-session compute estimate | Reconfigure high-cost activities |
| Maintenance | Impact list, rollback and progress mapping | Keep previous version available where safe |

Production progression runs from manual authoring to assisted drafting, supervised release and eventually autonomous operation. Only the supervised release policy is agreed for initial public courses.

## Detailed requirements and proposed checks

### R03-01 · Initiate production

**Baseline** · FAC-01

Accept a title, certification target, outline, syllabus, permitted repository, playlist, textbook or market opportunity. Support curated, directed and eventually autonomous initiation. Show assumed language, entry level, difficulty, theory-to-practice balance, duration, cost and maintenance needs.

![R03-01 · Receive brief → Resolve constraints → Propose scope → Save specification](figures/R03-01.svg)

[Editable Mermaid](figures/R03-01.mmd) · [Vector diagram](figures/R03-01.svg)

**Acceptance example** · A title alone yields an editable brief. Pinned sources remain pinned after regeneration. A request for a micro-lesson and a full-year course produce different assessment plans.

### R03-02 · Curate sources responsibly

**Baseline** · FAC-02

Search authorized APIs, official documentation, repositories, open textbooks, datasets, courseware, research, videos and internal assets. Record owner, version, terms, attribution, access method, concept, level, freshness and replacement. Keep roadmap.sh link-only pending permission for automated use.

![R03-02 · Discover sources → Check rights → Evaluate quality → Record fallback](figures/R03-02.svg)

[Editable Mermaid](figures/R03-02.mmd) · [Vector diagram](figures/R03-02.svg)

**Acceptance example** · An unavailable video leaves the original lesson usable. An unknown license blocks copying. A later permission change identifies every affected release before re-publication.

### R03-03 · Build reusable knowledge

**Baseline** · FAC-03 FAC-04

Maintain domain, discipline, programme, path, course, module, lesson, component and asset relationships. Link each objective to concepts, demonstrable skills, practice, assessment and evidence. Reuse a pinned asset across courses while tailoring the surrounding explanation.

![R03-03 · Map concepts → Order prerequisites → Align activities → Check coverage](figures/R03-03.svg)

[Editable Mermaid](figures/R03-03.mmd) · [Vector diagram](figures/R03-03.svg)

**Acceptance example** · A cyclic prerequisite or an objective without a test appears in the review queue. Updating a shared Git explanation creates a draft revision without altering a published course.

### R03-04 · Produce and review a course

**Baseline** · FAC-04 FAC-05 FAC-06

Coordinate subject research, instructional design, writing, multimedia, lab development, rubrics and review. Verify factual support, depth, age suitability, accessibility, correct answers, lab execution, infrastructure cost and coverage. Simulate beginner and advanced journeys and collect real learner feedback.

![R03-04 · Draft components → Run checks → Resolve defects → Approve release](figures/R03-04.svg)

[Editable Mermaid](figures/R03-04.mmd) · [Vector diagram](figures/R03-04.svg)

**Acceptance example** · A wrong reference solution blocks release even if automated prose checks pass. A reviewer can inspect evidence, regenerate one component and approve a specific version. Level 3 always requires publication approval.

### R03-05 · Maintain published versions

**Baseline** · FAC-06 FAC-07

Monitor broken links, changed interfaces, curricula, learner questions, failures and dropout. Produce an impact list, compare versions and retain rollback. Separate promotional drafting from campaign distribution. Prepare previews, landing pages, social copy, brochures, SEO metadata, thumbnails and pricing suggestions.

![R03-05 · Detect change → Assess impact → Retest revision → Map progress](figures/R03-05.svg)

[Editable Mermaid](figures/R03-05.mmd) · [Vector diagram](figures/R03-05.svg)

**Acceptance example** · A revised dependency breaks a lab. Keep the last working release available where safe. Show a migration preview before changing a learner’s saved environment. No marketing message is sent by draft approval.

### R03-06 · Build a private course

**Baseline** · CAT-03 CAT-04

Assemble from personal uploads and approved material. Quote generation and updates. Preserve versions, edits, permitted exports and private assessments. Sharing a course requires permission for the included assets. Apply an independent certification rubric.

![R03-06 · Import material → Fill gaps → Edit lessons → Share selectively](figures/R03-06.svg)

[Editable Mermaid](figures/R03-06.mmd) · [Vector diagram](figures/R03-06.svg)

**Acceptance example** · A private document remains outside shared search. Regenerating one lesson preserves edits elsewhere. Sharing a permitted outline excludes private attachments unless separately authorized.

## Open decisions

Which editorial failures always require a person? What evidence authorizes Level 4 publishing and Level 5 commercial autonomy? Who owns long-term updates to personal courses?

[Back to master](Master.md) · [Next round](Round_04.md)


## v0.3 · MVP scope addition

In the first release a human establishes the source set. The platform accepts a lesson even if no generator created it. Keep private provenance and separate learner files. Require a digest-bound approval for every substantive change.

| Prior item | MVP ID | Selected portion | Later or open |
|---|---|---|---|
| R03-01 · Initiate production | M12 | Curator-initiated production | Market-driven initiation |
| R03-02 · Curate sources responsibly | M12 M13 | Allowlisted sources and rights | Automated discovery connectors |
| R03-03 · Build reusable knowledge | M12 M15 | Stable outcomes and versioned assets | Full cross-course knowledge graph |
| R03-04 · Produce and review a course | M12 M13 | Component validation and human approval | Policy-based autonomous release |
| R03-05 · Maintain published versions | M13 M14 | Versioning and controlled rollback | Automated campaigns and freshness monitoring |
| R03-06 · Build a private course | M12 | Operator source collections only | Private student course generation |

[Separate MVP PRD](MVP.md) · [Architecture](Architecture.md) · [Work packages](Delivery.md) · [Master](Master.md)
