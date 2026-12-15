# Academy and Personal AI University

**Master PRD · v0.3 · 15 December 2026 · Product direction and release map**

Build a course once, teach it in several ways and retain evidence of what each student can do. A published course must remain usable through the connected LMS when the authoring workstation and every model endpoint are offline. A learner who requests help may start a separate, metered teaching session grounded in the exact activity on screen.

## What changed in this edition

| Document | What it governs |
|---|---|
| [MVP PRD · 1.0](MVP.md) | Release scope, user journeys, measurable acceptance criteria, course portfolio and launch conditions |
| [Implementation architecture · 1.0](Architecture.md) | Ownership, integration contracts, data model, hosting, failure paths and OpenMAIC evidence |
| [Delivery plan · 1.0](Delivery.md) | Work packages, dependencies, test evidence and release gates |
| [Scope crosswalk](Crosswalk.md) | Mapping of all 38 previous items to first release, later work or unresolved decisions |

The original 50 decisions, 38 round items, 39 visuals and 12 baseline tests remain in the product record. Each round now ends with a dated scope addition. The earlier launch sequence, technical possibilities and estimates remain historical proposals. The separate MVP PRD governs release planning. A deferral has no effect on long-term scope.

## Product boundaries

![Two products and one optional teaching service](figures/Boundaries.svg)

**PD-051 · Separate platform and production.** A platform engineer can integrate a manually authored package without an authoring service. An editor can develop a course without access to the student database. Each system has its own permissions, budget, release schedule and test data.

**PD-052 · Curate before generating.** A human selects sources for each course in the initial workflow. AI works within the approved collection, identifies gaps, drafts learning components and proposes revisions. A human approves the precise revision to release. Autonomous discovery remains a future mode.

**PD-053 · Evaluate OpenMAIC in two roles.** Test private authoring independently from live teaching. OpenMAIC is the preferred live tutor candidate. Its scene-aware, multi-agent and whiteboard paths require a successful independent client test before student deployment. The learner can decline tutoring without losing purchased instruction.

**PD-054 · Keep learning records portable.** This is a proposed implementation rule. Use stable IDs for objectives, activities, content versions and attempts. A tool change cannot invalidate earned evidence. A renderer that cannot report a result may illustrate a concept while a native task supplies the evidence.

**PD-055 · Separate publication from enrolment.** Proposed release policy. Approving a package produces a sealed version. An explicit catalogue action makes it available to eligible learners. Existing enrolments keep their version until reviewed migration. Withdrawal of unsafe material overrides pinning with an explanation and a replacement route.

## How to read the portfolio

Use the numbered rounds for product intent, the crosswalk for the selected portion, M01–M15 for testable requirements, and W01–W18 for work assignments. The pilot validates one workflow. The catalogue target remains 10–12 technical courses plus six academic subjects. A prototype, paid beta and completed catalogue have different completion criteria.

## Prior master retained below

The following text and linked rounds preserve the earlier planning record. All new dates, target figures and estimates in this edition refer to proposals unless explicitly identified as prior decisions or observed results.

# AI Academy and Personal AI University

**Master product requirements · v0.2 · 14 December 2026**

The academy sells reviewed courses. The personal university builds a path around each learner’s goals. Both use the same content, labs and competency evidence. The first five rounds record product direction. Round 06 is a discussion draft. Specific examples, thresholds, release order and implementation choices remain proposals unless confirmed.

## Discovery rounds

| Open sub-PRD | PD range | Items | Status |
|---|---|---:|---|
| [R01 · Academy and personal university](Round_01.md) | 01–12 | 5 | Agreed direction |
| [R02 · Learning workspace and walkthroughs](Round_02.md) | 13–25 | 6 | Agreed direction |
| [R03 · Course Factory and resource curation](Round_03.md) | 26–33 | 6 | Agreed direction |
| [R04 · Simulation studio, labs and local computing](Round_04.md) | 34–43 | 7 | Agreed direction |
| [R05 · Learning intelligence and personal instruction](Round_05.md) | 44–50 | 7 | Agreed direction |
| [R06 · Application ecosystem • discussion draft](Round_06.md) | Open | 7 | Discussion draft |

## How the requirements connect

A published course in R01 draws its content from R03. R02 presents a lesson and opens the R04 workspace. R05 evaluates the attempt, updates the learner profile and recommends the next activity. When a lesson needs improvement, the operator receives evidence for a revision in R03.

**Example handoff.** R01-03 checks the spending allowance before R05-01 offers a paid intervention. R02-04 requests permission before the instructor demonstrates a step. R04-05 limits access to local resources. R05-04 distinguishes assisted work from independent evidence. Approval at one stage does not imply approval at another.

## Review and version control

- The [original PRD](Baseline.md) preserves the decision register, stakeholder goals, cross-cutting requirements, 12 tests, proposed sequencing, metrics and open issues.
- Each round has a stable R identifier. Each item includes its baseline references, an editable workflow and either an acceptance example or a decision question.
- For each future discovery round, add one linked document, record the answers and their status, update affected references and retain previous versions. Keep architecture choices and engineering tasks separate until product approval.
- The downloadable package includes Register.csv for filtering, vector figures, Mermaid source files and the capacity chart data. The single-file reader embeds diagrams and editable source.

**Change since v0.1** · The previous condensed draft is retained intact. Five detailed sub-PRDs expand the decisions. Seven questions from the application discussion are isolated from approved scope. Workflow drawings are reconstructed from the discussions at requirement level.
