# AduVantage

AduVantage is developing a learning platform for technology professionals and students preparing for Cambridge O Level and AS & A Level examinations.

The platform will bring coursework, practical labs and assessments into one workspace. Learners will be able to request AI guidance on the task in front of them and see which skills they have demonstrated independently.

## Product design

- **Learning platform.** Learners will be able to resume courses across devices, practise in interactive environments and track progress against learning objectives.
- **Course production.** Editors will select sources, review AI-assisted drafts and validate exercises before publishing a versioned course.
- **AI tutoring.** Learners will be able to request explanations, visual guidance and feedback on submitted work. Standard lessons will remain available independently of live AI services.

## Development preview

The [Course Factory](docs/Development.md#private-course-factory) is a separate workstation application for preparing lessons, collecting permitted source material and handing reviewed releases to the platform.

The [developer guide](docs/Development.md) covers local setup and the optional tutor pilot. The pilot uses test credits and runs without external AI by default. Live provider verification and commercial billing remain release requirements.

AILMS is the product and engineering repository for AduVantage. Four pilot courses cover data analytics, physics, mathematics and programming with Python and SQL. Each includes an interactive preview and a second lesson available through pilot enrolment. Learners can resume saved exercises, review timed practice and track assisted work.

Start with the [engineering handoff](docs/HANDOFF.md) for setup, acceptance checks, operating procedures and remaining release requirements.

| Documentation | Scope |
|---|---|
| [Product requirements](docs/Master.md) | Product vision and capabilities |
| [MVP requirements](docs/MVP.md) | Initial release and acceptance criteria |
| [Architecture](docs/Architecture.md) | Proposed system boundaries, interfaces and data ownership |
| [Delivery plan](docs/Delivery.md) | Implementation sequence, dependencies and release criteria |
| [OpenMAIC evaluation](docs/openmaic/README.md) | Findings and outstanding integration questions |

[Documentation index](docs/README.md) · [Engineering backlog](docs/Delivery_backlog.csv) · [Acceptance register](docs/Acceptance.csv)
