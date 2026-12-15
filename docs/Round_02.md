[Master PRD](Master.md) · [Baseline](Baseline.md) · Round 02 · v0.2

# Learning workspace and walkthroughs

**Agreed direction** · Students can move between explanation, demonstration, practice and assessment while retaining their work and understanding what the instructor can see.

## A learner or operator journey

A student reads about Docker, watches an SVG explanation of layers, launches a terminal and gets stuck. The instructor highlights the relevant output. After a demonstration, the student takes control and solves a variation. The original lesson, saved note and attempt remain linked.

### Walkthrough control ladder

| Level | Instructor role | Who acts |
|---|---|---|
| 0 | Independent mode | Learner works alone |
| 1 | Assistant | Learner requests help |
| 2 | Observer | Learner works with scoped observation |
| 3 | Guide | Learner follows highlights and cues |
| 4 | Demonstrator | Instructor performs the approved step |
| 5 | Interactive instructor | Instructor hands back control and tests a variation |

Observation can be revoked at every level. Prepared guidance remains usable when the budget for live inference is exhausted.

## Detailed requirements and proposed checks

### R02-01 · Keep one workspace

**Baseline** · WRK-01 WRK-02

Provide navigation, lesson or lab, instructor and tools as collapsible panels. Preserve bookmarks, code, lesson position, notes and checkpoints. Support Read, Watch, Listen, Learn with AI, Follow along, Practise, Explore, Revise, Challenge, Examine and Build.

![R02-01 · Open objective → Arrange panels → Switch mode → Resume context](figures/R02-01.svg)

[Editable Mermaid](figures/R02-01.mmd) · [Vector diagram](figures/R02-01.svg)

**Acceptance example** · Switch from an annotated video to a lab and then back. Restore the timestamp and notes. On another device, explicitly identify any work that remains local.

### R02-02 · Compose a substantial lesson

**Baseline** · WRK-03

Start with an outcome and a real problem. Mix theory, definitions, analogy, diagrams, comparisons, worked examples, misconceptions and annotated references. Connect demonstrations to guided work, troubleshooting, independent practice, summary and recall. Explain why the steps work.

![R02-02 · Motivate → Explain visually → Practise → Check transfer](figures/R02-02.svg)

[Editable Mermaid](figures/R02-02.mmd) · [Vector diagram](figures/R02-02.svg)

**Acceptance example** · For a container lesson, the reviewer finds an isolation diagram, launch exercise, failed-start diagnosis and unseen deployment task. A video watched to the end cannot by itself pass that task.

### R02-03 · Choose a teaching medium

**Baseline** · WRK-02 WRK-04

Default to text, SVG and screen overlays. Allow voice, avatars, narrated video, podcasts, searchable transcripts, translations, whiteboards, formulas, plots, 3D and scientific simulation. Preserve meaning through captions, text descriptions, keyboard controls and pause.

![R02-03 · Select concept → Select medium → Interact → Save explanation](figures/R02-03.svg)

[Editable Mermaid](figures/R02-03.mmd) · [Vector diagram](figures/R02-03.svg)

**Acceptance example** · A learner who cannot use animation reads the ordered steps and completes the same exercise. Switching language preserves code identifiers and current task state.

### R02-04 · Guide a real action

**Baseline** · WRK-05 DES-03

Support levels 0 independent, 1 requested assistant, 2 observer, 3 guide, 4 demonstrator and 5 interactive handoff. Ask before expanding scope. In the LMS use component state, in hosted apps use authorized instrumentation and in external apps use a permitted companion.

![R02-04 · Locate control → Highlight target → Observe result → Advance or retry](figures/R02-04.svg)

[Editable Mermaid](figures/R02-04.mmd) · [Vector diagram](figures/R02-04.svg)

**Acceptance example** · Highlight a repository-name field. An incorrect value keeps the step open. If the UI has changed, pause instead of clicking a guessed location. The learner can stop and finish manually.

### R02-05 · Make study material reusable

**Baseline** · WRK-04 LRN-05

Attach annotations, smart notes, flashcards, mind maps, bookmarks and cheat sheets to the relevant version. Offer downloadable permitted resources. Distinguish personal from shared notes. Discussions, challenges, streaks and achievements should encourage practice.

![R02-05 · Select passage → Save note → Schedule recall → Test again](figures/R02-05.svg)

[Editable Mermaid](figures/R02-05.mmd) · [Vector diagram](figures/R02-05.svg)

**Acceptance example** · The learner saves a card offline and edits it elsewhere. Present conflicting edits on reconnect. Repeatedly viewing the card earns no independent competency credit.

### R02-06 · Protect independent practice

**Baseline** · ASM-01 ASM-02

Allow free exploration and adaptive recommendations. Explain assessment restrictions in advance. A learner requesting a full solution can move to assisted practice without losing evidence of earlier independent attempts.

![R02-06 · Choose challenge → Show allowed aids → Record assistance → Offer fresh task](figures/R02-06.svg)

[Editable Mermaid](figures/R02-06.mmd) · [Vector diagram](figures/R02-06.svg)

**Acceptance example** · After an instructor completes the last step, the record shows guided completion. The next independent attempt uses a new problem with equivalent difficulty.

## Open decisions

Which layouts should be supported on small screens? What role should human teachers have? Which course activities require offline support at launch?

[Back to master](Master.md) · [Next round](Round_03.md)


## v0.3 · MVP scope addition

Present prepared text, SVG and interactive controls before optional assistance. Only instantiate the tutor after consent. Show a pending action, a stop control and a visible transition back to independent work.

| Prior item | MVP ID | Selected portion | Later or open |
|---|---|---|---|
| R02-01 · Keep one workspace | M04 | Responsive lesson canvas and checkpoint | Fully rearrangeable multidisplay workspace |
| R02-02 · Compose a substantial lesson | M05 M07 | Worked lesson with fresh practice | All eleven modes for every subject |
| R02-03 · Choose a teaching medium | M05 M10 | Text, SVG, formulas and bounded cues | Avatar, voice and 3D production |
| R02-04 · Guide a real action | M09 M10 | Guidance inside an approved activity | Desktop observation and control |
| R02-05 · Make study material reusable | M04 M08 | Notes, bookmarks and topic revision | Offline conflict handling and social learning |
| R02-06 · Protect independent practice | M07 M08 | Separate assisted and independent attempts | Advanced adaptive examinations |

[Separate MVP PRD](MVP.md) · [Architecture](Architecture.md) · [Work packages](Delivery.md) · [Master](Master.md)
