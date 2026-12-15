# AI Academy and Personal AI University
## Product requirements document · v0.1

**14 December 2026 · Discovery sessions 01–05 · Draft for product review**

The academy sells reviewed courses. The personal university turns a learner’s goal, prior knowledge and available time into a tailored programme. Both use the same lessons, practice environments and competency records. A learner can move from reading a concept to demonstrating it on their own computer without losing their place.

**How to use this document.** PD identifiers record the agreed direction. The requirements below translate those decisions into observable behaviour. Acceptance scenarios, release sequencing and measures are proposals for review. An item in scope carries no automatic commitment to launch timing. Architecture and engineering tasks follow product review.

## 1 · Decision register

| Session | Decisions carried forward |
|---|---|
| 01 · PD-001–012 | Operate a platform-owned academy and personal university. Cover professional IT, programming, AI and school through university education. Start at Level 3 with human publication approval and progress toward Level 5 autonomy. Offer limited free lessons, hybrid commerce, paid AI by usage and hybrid infrastructure. Retain the breadth of the vision across releases. |
| 02 · PD-013–025 | Persistent configurable workspace, eleven learning modes, composable lessons, text and SVG by default, overlays, voice, avatars, whiteboards and demonstrations. Permit scoped AI control. Allow free exploration and adaptive guidance. Certification requires demonstrated competency. Support formal curricula and optional personal materials. |
| 03 · PD-026–035 | Accept an optional curated list or a course objective. Automate research, production and marketing preparation. Reuse versioned knowledge. Support micro-lessons through multi-year programmes, editable personal courses, in-house simulators and private course environments. |
| 04 · PD-036–043 | Offer on-demand simulations, collaborative labs, a high-priority desktop companion with local compute, an autonomous simulation studio, persistent workspaces, dynamic provisioning and reusable components. Defer the general-purpose playground until its cost is understood. |
| 05 · PD-044 | Let learners configure proactive intervention and cap its cost. |
| PD-045 | Persist instructor personality, language, voice, depth and teaching style. |
| PD-046 | Offer optional diagnostics for published courses. Start personalized programmes with a diagnostic stage. |
| PD-047 | Maintain a lifelong competency passport with selective sharing. |
| PD-048 | Include formal exam preparation, handwritten work, marking schemes, mock exams and readiness estimates. |
| PD-049 | Provide AI project supervision across milestones, submissions, reviews and final defence. |
| PD-050 | Accept external evidence and validate prior learning before granting competency credit. |

## 2 · Who benefits and what success looks like

| Person | Job to complete | Evidence of success |
|---|---|---|
| Professional learner | Learn a job skill and apply it independently | A new practical task passes a published rubric |
| School or university learner | Find a weak topic and improve before an exam | An unseen question shows improvement under comparable conditions |
| Goal-driven learner | Build a plan around existing skills, budget and schedule | A diagnostic changes the plan and prior mastery carries forward |
| Parent or guardian | Supervise permitted learning and spending | A budget holds and the guardian can see authorized progress |
| Course operator | Publish an accurate, maintainable course with little manual authoring | Review a complete draft with runnable labs, evidence and unresolved issues |
| Platform operator | Keep delivery affordable and reliable | Trace costs and failures to an activity, version and execution location |

A separate instructor marketplace, enterprise tenancy and white-label resale have no launch commitment. Live human tutoring and teacher-managed classes remain open. Collaboration between learners is approved.

## 3 · Two journeys that define the product

### A professional learner moves between web and desktop

A learner requests a DevOps plan for two hours a day. They provide an existing project and demonstrate Git proficiency. The plan skips introductory Git practice and assigns a service deployment exercise. The learner opens the desktop companion and sees the same lesson, previous question and next task as on the web.

The companion explains what it needs to run locally. The learner selects a project folder and declines access to unrelated files. A prepared overlay points to the next control. After an error, the learner authorizes a paid hint. The instructor explains the issue with a diagram. The learner resumes tomorrow from a checkpoint and completes a different deployment independently. The passport records both attempts with their different levels of assistance.

### A school learner prepares for an exam

A learner chooses a curriculum, subject and exam year, then uploads a handwritten solution. The system displays its transcription and flags ambiguous symbols. The learner corrects a misread denominator before requesting AI marking. The review identifies the first incorrect step, shows the associated marks and offers a fraction diagram. An unseen follow-up question checks the same skill. The dashboard separates the practice result from the timed mock score.

## 4 · Functional requirements

### CAT · Catalogue, enrolment and personalized programmes

- **CAT-01** Browse by subject, grade, curriculum, role, skill, language, difficulty and time. Show outcomes, prerequisites, previews, reviews, required equipment, expected lab costs and AI options before purchase.
- **CAT-02** Accept goals, target dates, hours, budget, hardware constraints and optional personal sources. Explain any mismatch between goals and time. Let learners revise the plan.
- **CAT-03** Assemble approved resources before proposing paid generation for gaps. Show the scope and cost before generating. Preserve private drafts, lesson-level edits, regeneration history, downloads and permission-controlled sharing. An update must preserve the learner’s own edits or show conflicts.
- **CAT-04** Tie credentials for personal programmes to a defined competency assessment. A learner’s edits cannot silently weaken an assessed standard.

### FAC · Course production and resource intelligence

1. **FAC-01** Accept a title, goal, syllabus, permitted source collection or market opportunity. Optional curation lets the operator pin, exclude or prioritize sources. Manual and assisted editing remain available.
2. **FAC-02** Record source, owner, version, permitted use, attribution, review date and fallback. Distinguish discovery, linking, embedding, adaptation and redistribution. Keep unknown permissions out of automated reuse. Treat roadmap.sh as a reference link pending permission for deeper integration.
3. **FAC-03** Map concepts, prerequisite relationships, skills and objectives to modules, lessons, activities and evidence. Flag missing prerequisites, circular dependencies and outcomes with no assessment.
4. **FAC-04** Generate explanations, examples, visual assets, exercises, solutions, labs and assessments. Allow reviewers to replace one component without rebuilding unrelated material. A published release pins component versions.
5. **FAC-05** Check source support, instructional depth, answer correctness, accessible alternatives, technical execution, syllabus coverage, age suitability and operating cost. Run example learner journeys to detect gaps. A failed required check blocks publication and identifies the affected lesson.
6. **FAC-06** At Level 3, a human approves the release. Produce landing pages, thumbnails, sample lessons, promotional copy, email and social drafts, brochures and pricing suggestions. Keep authorization to distribute campaigns separate from course approval.
7. **FAC-07** Monitor broken resources, changes in software and curricula, repeated learner errors, lab failures and dropout. Propose revisions with a change summary, test results, rollback and progress mapping. Level 5 adds autonomous opportunity selection, production, release and maintenance within policies still to be agreed.

### WRK · Learning workspace

**WRK-01** Preserve navigation, lesson position, instructor thread, notes, tools and lab checkpoints across supported devices. Separate locally saved work from synchronized work. Make a conflict visible before overwriting changes.

**WRK-02** Support Read, Watch, Listen, Learn with AI, Follow along, Practise, Explore, Revise, Challenge, Examine and Build. A mode change retains the current objective. Use text, SVG diagrams and contextual overlays by default. Offer narration, podcasts, searchable transcripts, whiteboards, annotated screenshots, animation, interactive plots, 3D views, voice, avatars and video where useful.

**WRK-03** A lesson may combine motivation, theory, derivations, analogies, worked examples, misconceptions, demonstrations, guided practice, troubleshooting, independent work, summaries, references and assessments. A reviewer sees which components support each outcome.

**WRK-04** Support annotations, smart notebooks, bookmarks, mind maps, flashcards, spaced revision, offline packages and synchronization. Include peer discussions, optional challenges, achievements and streaks. Participation rewards never grant mastery.

**WRK-05** Walkthroughs progress from independent work to requested help, observation, guided overlays, demonstration and interactive handoff. Validate the resulting state before advancing. If the target control changes, pause and offer a text alternative. Preserve keyboard access and a visible stop control.
### DES · Desktop companion and local computing

**DES-01** Give the learner a desktop home with recent courses, conversations, project files, active labs, saved checkpoints and a clear Resume action. The instructor stays available beside a supported application. The learner can inspect the context the instructor can see.

**DES-02** Check compatibility for the requested exercise. Explain downloads, local resource needs, network use and synchronization before launch. Recommend browser execution when sufficient, local execution when compatible and hosted compute as an explicit fallback. Declining installation leaves supported web learning available.

**DES-03** Request separate permissions for viewing a selected window, reading a folder, modifying a project, running a lab action and uploading selected evidence. Display the active scope. Revocation stops further access. Closing a course ends session grants. Show a history of actions and distinguish learner changes from instructor changes.

**DES-04** Support local runtimes, containers, editors, browser guidance, compatible GPUs and offline practice. Preview cleanup and preserve learner work. Local inference is a candidate capability. Whether a learner-owned model attracts a platform AI fee remains open under the paid-usage policy.

### LAB · Laboratories, simulations and collaboration

| ID | Required behaviour |
|---|---|
| LAB-01 | Give each learner a persistent private course workspace. Allocate compute on demand. Save files, configuration, data, supported simulation state and evidence. Show which processes must restart after resume. |
| LAB-02 | Choose among browser activities, local or hosted containers, multi-service labs, isolated virtual machines, GPU workloads and real-cloud sandboxes. State which behaviours an emulator reproduces and which need real infrastructure. |
| LAB-03 | The studio first seeks a tested engine, then composes components, then generates new code when needed. Version the engine, template, scenario, learner instance and teaching session independently. |
| LAB-04 | Generate illustrations, animations, manipulable models, experiments and assessment tasks from shared components. The internal learning SDK must support rendering, controls, events, persistence, grading, accessibility, localization and AI guidance. |
| LAB-05 | Permit a learner to request a new scenario. Quote generation and compute separately. Validate generated behaviour against reference cases before presenting it as a graded activity. Keep unvalidated experiments labelled and outside certification. |
| LAB-06 | Permit invited collaborators to observe or edit within the shared lab. Identify individual contributions, revoke access and keep unrelated projects private. Require individual evidence for individual credentials. |
| LAB-07 | Provide launch, checkpoint, idle suspension, restoration, reset and archive. Show billing state and preserve the last good checkpoint if restoration fails. Require confirmation before discarding student work. |
| LAB-08 | Defer the general-purpose playground. Evaluate storage quotas, local-first projects, idle cost and export before offering persistent hosted capacity. |

**Reference lab.** In an object-storage emulator, create a bucket, upload a file and retrieve it through a script. Grade the returned content and resource state. A correct sequence of clicks with an incorrect file fails. A different valid solution passes. An emulator outage records an infrastructure error and preserves the attempt.

### LRN · Personal instructor and learner model

- **LRN-01** Maintain a shared concept graph and a personal evidence record. Track goals, schedule, prior knowledge, misconceptions, retention, preferences, resources, budget and assistance received. Let learners inspect and challenge inferences.
- **LRN-02** Preserve instructor preferences across sessions. Offer concise expert, friendly mentor, Socratic, examination and age-appropriate styles. Let learners request teaching, simplification, deeper explanation, visual demonstration, critique, debate, revision or a chance to teach the concept back.
- **LRN-03** Offer manual, economy, balanced and intensive assistance. Configurable triggers include repeated errors and a learner-requested time threshold. A pause alone does not establish confusion. A proactive paid intervention requires an active grant and remaining budget.
- **LRN-04** Escalate from a prompt to reconsider, through concept cues, hints, error identification, analogous examples and guided steps, to a full demonstration. Record the highest assistance used. Restore learner control and offer a fresh independent task.
- **LRN-05** Diagnose a missing prerequisite, retrieve existing remediation, offer paid generation for gaps and reassess before returning to the original lesson. Save generated material for later review. Schedule revision from performance and elapsed time.
- **LRN-06** Keep session, lesson, course, cross-course and long-term context distinguishable. Show why a recommendation appears. Support correction, export and appropriate deletion of personal memory.
- **LRN-07** Show today’s plan, milestones, upcoming exams, gaps, retention risks, independent and assisted results, spending, portfolio, career targets and estimated completion range. Allow the learner to adjust pace and freely explore.

### ASM · Assessment, credentials and project supervision

**ASM-01** Separate completion, demonstrated ability and evidence freshness. Proposed levels range from L0 unassessed through L1 recognition, L2 explanation, L3 familiar application, L4 independent transfer and L5 design and evaluation. Store the task version, rubric, attempt, evidence, assistance, date and evaluator. Avoid a single unexplained mastery percentage.

**ASM-02** Support selected responses, matching, ordering, numerical work, proofs, diagrams, written and oral answers, code, practical tasks and project reviews. Define allowed aids before an attempt. Distinguish practice, timed mocks and credential assessments. Flag uncertainty for review and support challenges to a result.

**ASM-03** Map curriculum authority, syllabus version, exam year, topic and learning outcome. Provide authorized past papers, marking schemes, timed mocks, handwriting review, stepwise feedback and personalized revision. Display uncertainty and evidence behind readiness estimates. Launch boards and subjects remain open.

**ASM-04** Accept certificates, transcripts, portfolios, repositories and experience claims. Propose a targeted validation task. Distinguish imported, assessed and verified evidence in the passport. Permit selective, revocable sharing and carry valid competencies into other courses.

**ASM-05** Supervise projects over time. Agree scope, milestones and rubrics. Review changes, conduct technical discussions and record independent contribution. Link approved work to a portfolio. Include career guidance, interview simulations and skill-gap recommendations.

### COM · Payments, trust and operations

**COM-01** Support previews, individual purchases, subscriptions, bundles, lab allowances, metered compute and exam fees. All learner AI use is metered and paid. Proposed baseline access includes published lessons, prepared overlays, replay of saved explanations, standard assessments and rule-based revision without fresh inference.

**COM-02** Display estimates, spending authority, actual charges and receipts. Separate course access, AI use and compute. Support per-session, daily, monthly and guardian limits. At a limit, pause paid actions and preserve progress. Prevent duplicate charges on retries. Pricing, currency, refunds and failed-operation rules require approval.

**COM-03** Provide roles for content review, platform operations and guardian oversight. Minimize collection from minors and personal devices. Restrict sharing, apply age-appropriate defaults and separate private student uploads from reusable course sources. Define country-specific policies before opening enrolment to minors.

**COM-04** Report course conversion, learning outcomes, engagement, delivery cost, failed labs and AI quality by version. Preserve model choice and evaluation history under hybrid hosting. Support campaigns, referrals, discounts and operational review of problems.

## 5 · Proposed acceptance tests

| Test | Scenario | Pass condition |
|---|---|---|
| T01 · FAC | Generate from a title and a source with unclear rights | Draft identifies the gap, excludes restricted reuse and awaits Level 3 approval |
| T02 · WRK | Switch from an explanation to a lab and back | Same objective, notes and position are restored |
| T03 · DES | Revoke observation mid-walkthrough | Further capture stops and the instructor shows that context is unavailable |
| T04 · DES, COM | Local hardware cannot run the lab | A priced alternative is shown and no paid machine starts without authorization |
| T05 · LAB | Two learners launch the same scenario, then one resets | The other learner’s state remains intact |
| T06 · LAB | Generate a pendulum scenario outside the model’s validated range | The studio flags the limitation and withholds graded use |
| T07 · LRN, COM | Two paid actions compete for the final budget allowance | Combined authorized spending stays within the cap and the learner can continue standard work |
| T08 · ASM | A tutor completes a task and the learner later solves a new one alone | The passport separates assisted practice from independent evidence |
| T09 · ASM | A handwritten minus sign is ambiguous | The learner can correct transcription before marks are finalized |
| T10 · ASM | A learner imports a certificate and passes only part of a challenge | Only demonstrated competencies receive credit |
| T11 · CAT, COM | Open a previously generated private lesson twice | No new inference charge occurs and another learner cannot access it |
| T12 · FAC, LAB | Update a course while a lab is in progress | Keep a resumable version or obtain approval for a tested migration |

## 6 · Proposed delivery sequence

| Stage | Product proof | Decision before expansion |
|---|---|---|
| Pilot | One complete DevOps module from curated input through reviewed publication, local practice, paid help, independent verification and passport entry | Can a learner finish without staff intervention and without an unexpected charge? |
| Academic pilot | One mathematics unit with SVG interaction, handwritten work, mock examination and guardian controls | Can reviewers reproduce the marks and resolve uncertain readings? |
| Personalized programmes | Diagnostic planning, private generation, project supervision and cross-course credit | Do learners save time while meeting the same independent standard? |
| Expansion | Collaboration, additional runtime types, simulation studio, multimedia and broader curricula | Which activities justify hosting costs and ongoing validation? |
| Autonomy | Controlled release automation, demand research, maintenance and commercial workflows | Which categories can pass quality and cost checks without routine approval? |

The sequence is provisional. Desktop computing remains a priority. General-purpose hosted playgrounds require a separate economic decision.

## 7 · Measurement and outstanding decisions

**Primary proposed measure** — proportion of learners who independently pass a new task within 30 days of starting its skill module. Report the denominator, sample size and assisted practice separately. Track later retention to detect short-lived gains.

| Area | Additional measures |
|---|---|
| Learning | Delayed reassessment, time to independent success, grading appeals upheld |
| Production | Reviewer corrections per lesson, failed reference solutions, outdated material |
| Desktop and labs | Successful launches, time to readiness, restored checkpoints, local completion rate |
| Economics | AI cost per interaction, compute cost per completed lab, margin per active learner |
| Trust | Unexpected charges, revoked permissions still in use, privacy incidents |

Set performance targets after pilot baselines. Treat unauthorized charges and continued observation after revocation as release blockers.

**Questions for v0.2**

1. Which first audience, course, operating system and local application should the pilot support?
2. Which lessons and mandatory labs are included in the course price? How should local model usage, interrupted jobs and refunds work?
3. Which boards, grades, countries, languages and guardian controls come first?
4. What evidence, identity checks, permitted tools, retakes and appeals establish a verified credential?
5. Which desktop actions require confirmation each time, and which may use a temporary session grant?
6. Will teachers host live classes or conduct formal human reviews? Who may resolve disputes?
7. Which sources and simulator engines pass technical, cost and reuse review?
8. What publication thresholds and rollback rules unlock higher autonomy?

**Next handoff.** Once the release boundary and operating rules are agreed, map each requirement to software components, data ownership, permissions, interfaces and failure handling. Derive engineering stories linked to the acceptance tests. No technology stack or delivery dates are committed in this revision.
