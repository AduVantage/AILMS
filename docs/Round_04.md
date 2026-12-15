[Master PRD](Master.md) · [Baseline](Baseline.md) · Round 04 · v0.2

# Simulation studio, labs and local computing

**Agreed direction** · A student receives a private workspace per course. Compute runs when needed and the learner can resume the work later.

## A learner or operator journey

A cloud student opens a private training console, creates a bucket, uploads a file and retrieves it using a script. The instructor highlights the resource state. The evaluator compares the retrieved bytes with the expected content. A valid alternative command passes. A missing object fails even after every suggested click.

### Capacity comparison · illustrative planning scenario

![Illustrative allocated memory for concurrent and always-on labs](figures/Capacity.svg)

[Editable chart data](figures/Capacity.csv) · [Vector chart](figures/Capacity.svg)

At 512 MB per environment, 30,000 environments require 15,360 GB versus 256 GB for 500 active environments. These are decimal allocations, excluding runtime overhead and saved state. The 60-fold ratio describes concurrency assumptions, not a measured cost saving.

## Detailed requirements and proposed checks

### R04-01 · Choose where to run

**Baseline** · LAB-02 DES-02

Prefer a browser for SVG, JavaScript and suitable WebAssembly. Offer local or hosted containers, multi-service environments, isolated microVMs, full desktops, GPUs or a real-cloud sandbox according to the task. Show the limits of emulation. Restrict networking, storage and compute for student code.

![R04-01 · Check browser → Inspect local fit → Quote hosted cost → Launch by consent](figures/R04-01.svg)

[Editable Mermaid](figures/R04-01.mmd) · [Vector diagram](figures/R04-01.svg)

**Acceptance example** · A machine with insufficient memory receives a hosted quote. Declining leaves the lesson open and allocates no resources. A desktop-only task is not misrepresented as an equivalent browser exercise.

### R04-02 · Construct a simulator

**Baseline** · LAB-03 LAB-05

Find a validated simulator first, then compose tested components or generate missing code in isolation. Maintain engine, template, scenario, private instance and teaching session separately. Test expected outputs, limiting cases and failure behaviour before grading.

![R04-02 · Find engine → Compose or build → Test model → Register version](figures/R04-02.svg)

[Editable Mermaid](figures/R04-02.mmd) · [Vector diagram](figures/R04-02.svg)

**Acceptance example** · A load-balancing exercise can vary server count and delay per student. One invalid scenario is quarantined without rebuilding the shared engine or changing existing attempts.

### R04-03 · Make the experiment teach

**Baseline** · LAB-04 LAB-05

Provide shared drawing, animation, plots, instruments, controls, event capture, walkthroughs, persistence, localization and grading. A pendulum lesson can progress from a labelled diagram to a timed experiment using the same underlying model.

![R04-03 · Draw model → Animate behaviour → Change inputs → Measure result](figures/R04-03.svg)

[Editable Mermaid](figures/R04-03.mmd) · [Vector diagram](figures/R04-03.svg)

**Acceptance example** · Changing length updates motion and measurement consistently. Outside the validated model range, show the limitation and exclude the result from formal assessment.

### R04-04 · Preserve private state

**Baseline** · LAB-01 LAB-07

Save files, data, configuration, supported model state and assessment evidence. Explain restart-only processes, idle rules, active charges and retention. Keep the last good checkpoint after a restore error. Request confirmation before a destructive reset.

![R04-04 · Launch instance → Checkpoint work → Suspend compute → Restore or reset](figures/R04-04.svg)

[Editable Mermaid](figures/R04-04.mmd) · [Vector diagram](figures/R04-04.svg)

**Acceptance example** · Two students use the same template. One resets after a failed restore. The second student’s files and attempts remain unchanged. The first student can recover the last valid checkpoint.

### R04-05 · Use local computing

**Baseline** · DES-01 DES-03 DES-04

The companion supports local containers, editors, terminal output, browser guidance, local simulation and supported GPUs. Show package origin, downloads, selected folders, network needs and upload scope. Provide visible stop controls, action history and selective synchronization.

![R04-05 · Inspect capability → Grant scope → Run exercise → Review cleanup](figures/R04-05.svg)

[Editable Mermaid](figures/R04-05.mmd) · [Vector diagram](figures/R04-05.svg)

**Acceptance example** · A learner revokes window access mid-session. Observation stops immediately, unrelated files stay private and the learner retains manual control. Cleanup lists proposed removals and preserves personal projects.

### R04-06 · Collaborate and assess

**Baseline** · LAB-06 ASM-05

Offer view and edit roles in a shared lab, time-limited invitations and revocation. Record each student’s work, instructor actions and AI help. Verify resource state independently from the interface. Treat a runtime outage separately from an incorrect answer.

![R04-06 · Invite peers → Assign roles → Track work → Verify individually](figures/R04-06.svg)

[Editable Mermaid](figures/R04-06.mmd) · [Vector diagram](figures/R04-06.svg)

**Acceptance example** · A collaborator loses write permission while connected. New edits are rejected. The group can finish the project, but each learner must supply evidence for individual credit.

### R04-07 · Control playground costs

**Baseline** · LAB-08 COM-02

Defer permanent general-purpose hosting. Offer project export and local-first use before promising continuous capacity. In an illustrative model, 10,000 learners with three courses create 30,000 logical environments. Only 500 active environments at 512 MB each require 256 GB in decimal units before overhead.

![R04-07 · Estimate demand → Set quotas → Monitor idle time → Export work](figures/R04-07.svg)

[Editable Mermaid](figures/R04-07.mmd) · [Vector diagram](figures/R04-07.svg)

**Acceptance example** · A suspended workspace keeps permitted state while releasing compute. The spending view distinguishes retained storage from active execution and the learner can export before expiry.

## Open decisions

Which operating systems and applications come first? How long are checkpoints retained? Which labs require real cloud validation? What are the spending and retention rules for shared environments?

[Back to master](Master.md) · [Next round](Round_05.md)


## v0.3 · MVP scope addition

Prefer browser exercises with explicit limits. Test the actual control ranges, units and outputs. The desktop companion remains high priority in the wider programme. A browser lab must not imply that full desktop integration has shipped.

| Prior item | MVP ID | Selected portion | Later or open |
|---|---|---|---|
| R04-01 · Choose where to run | M06 | Browser-first, supported exercise types | Hosted clusters and real-cloud labs |
| R04-02 · Construct a simulator | M06 M13 | Approved widgets and templates | On-demand simulator code generation |
| R04-03 · Make the experiment teach | M05 M06 | Physics, graph and UI validation | Universal simulation studio |
| R04-04 · Preserve private state | M04 M07 | Saved supported state and reset | Long-running VM checkpoints |
| R04-05 · Use local computing | M06 | Local browser compute | Desktop companion remains a priority |
| R04-06 · Collaborate and assess | M07 | Individual evidence only | Peer sessions and shared labs |
| R04-07 · Control playground costs | M14 | Track activity cost | Hosted personal playground deferred |

[Separate MVP PRD](MVP.md) · [Architecture](Architecture.md) · [Work packages](Delivery.md) · [Master](Master.md)
