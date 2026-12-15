[Master PRD](Master.md) · [Baseline](Baseline.md) · Round 01 · v0.2

# Academy and personal university

**Agreed direction** · A customer should know what they will learn, what they will pay and how to prove the outcome before enrolling.

## A learner or operator journey

A professional with two hours a day wants to move from mechanical engineering into AI. Show the published path alongside an editable personal plan. If the available hours cannot cover all prerequisites, expose the shortfall and let the learner move the date or narrow the goal.

### What a purchase covers

| Experience | Included or prebuilt | Usage event |
|---|---|---|
| Academy | Preview and purchased material under the applicable plan | Ask the live instructor to create a new explanation |
| Personal university | Review existing plan and saved material | Generate a curriculum or replace a lesson with AI |
| Practical work | Included local or browser exercise | Start quoted hosted compute or request AI observation |
| Assessment | Published rubric and standard checks | Request AI evaluation where permitted |

A learner should see a single receipt with separate entries for course access, AI and compute. A subscription entitlement must never silently raise a guardian limit.

## Detailed requirements and proposed checks

### R01-01 · Choose an entry point

**Baseline** · CAT-01

Describe level, duration, required hardware, available languages, sample assessment and included lab time. Distinguish a free preview from an enrolled lesson. Preserve notes and progress when a learner purchases access.

![R01-01 · Explore catalogue → Select programme → Preview a lesson → Enrol](figures/R01-01.svg)

[Editable Mermaid](figures/R01-01.mmd) · [Vector diagram](figures/R01-01.svg)

**Acceptance example** · A preview learner finishes an included lesson and encounters a locked lab. Show the entitlement needed before allocating resources. After purchase, resume at the lab without a duplicate enrolment.

### R01-02 · Plan around a goal

**Baseline** · CAT-02 CAT-03

Ask for deadline, weekly hours, prior education, budget and optional resources. Explain why each module appears. Offer alternatives for expensive tasks and allow the learner to keep a desired topic even after testing out.

![R01-02 · Describe goal → Check prior skills → Find gaps → Approve plan](figures/R01-02.svg)

[Editable Mermaid](figures/R01-02.mmd) · [Vector diagram](figures/R01-02.svg)

**Acceptance example** · Given eight weeks at five hours per week and 52 required hours, show a 12-hour shortfall. A change to the deadline must update the schedule without losing validated competencies.

### R01-03 · Separate access from usage

**Baseline** · COM-01 COM-02

Support individual sales, subscriptions, bundles, paid certification and separately metered AI. Display any lab allowance and distinguish use of saved assets from a new model request. Usage controls include session, daily, monthly and guardian caps. Auto-recharge requires opt-in.

![R01-03 · Check entitlement → Estimate cost → Authorize limit → Issue receipt](figures/R01-03.svg)

[Editable Mermaid](figures/R01-03.mmd) · [Vector diagram](figures/R01-03.svg)

**Acceptance example** · With 3 credits available, two simultaneous 2-credit requests cannot both start at full cost. The declined action preserves the draft. Reopening the saved result incurs no inference charge.

### R01-04 · Serve both education tracks

**Baseline** · CAT-04 ASM-03

IT tracks organize around roles and practical skills. Academic tracks organize around grade, subject, syllabus year and exam outcomes. A shared concept can have different examples, difficulty and assessment standards in each track.

![R01-04 · Choose track → Map outcomes → Select practice → Verify outcome](figures/R01-04.svg)

[Editable Mermaid](figures/R01-04.mmd) · [Vector diagram](figures/R01-04.svg)

**Acceptance example** · A university student and a school pupil study vectors. Each sees appropriate notation and exercises. An easier assessment cannot silently grant the higher-level credential.

### R01-05 · Manage growth and cost

**Baseline** · COM-04

Compare enrolments, preview conversion, independent task success, refunds, lab consumption and inference costs by version. Keep learner spending distinct from course production costs. Monitor hosted and self-managed capacity separately.

![R01-05 · Observe demand → Estimate delivery → Release pilot → Review outcomes](figures/R01-05.svg)

[Editable Mermaid](figures/R01-05.mmd) · [Vector diagram](figures/R01-05.svg)

**Acceptance example** · A popular course has high completion but low independent success. Flag the assessment gap for review and preserve both measures in the report.

## Open decisions

Which course and audience should launch first? Which labs must be covered by a course purchase? How should unused credits, refunds and subscriptions interact?

[Back to master](Master.md) · [Next round](Round_02.md)


## v0.3 · MVP scope addition

Track orders and wallet events separately. The catalogue can show an academic module in preview while a reviewed professional course is sold. The dashboard preserves the learner’s place if access is restored.

| Prior item | MVP ID | Selected portion | Later or open |
|---|---|---|---|
| R01-01 · Choose an entry point | M01 M02 M03 | Catalogue, preview, account access and single purchase | Subscriptions and alternative bundles |
| R01-02 · Plan around a goal | M04 M08 | Next step based on performance | Personal degree plans and scheduling |
| R01-03 · Separate access from usage | M03 M11 | Per-use grants and receipts | Automatic recharge and team allowances |
| R01-04 · Serve both education tracks | M06 M15 | Technical and board-specific objectives | More boards and accreditation routes |
| R01-05 · Manage growth and cost | M12 M14 | Production budget and course reporting | Autonomous commercial decisions |

[Separate MVP PRD](MVP.md) · [Architecture](Architecture.md) · [Work packages](Delivery.md) · [Master](Master.md)
