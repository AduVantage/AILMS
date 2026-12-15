# AduVantage AILMS

An AI-assisted learning platform for professional technology courses and Cambridge O Level and AS & A Level subjects. Learners can study reviewed material, practise in an interactive lesson and request paid help grounded in their current activity.

**Project status — product specification and integration planning.** The repository currently contains documentation. The application, payment system and live teaching integration are planned work.

## Start here

| If you want to… | Read |
|---|---|
| Understand the long-term vision | [Master PRD v0.3](docs/Master.md) |
| See the proposed first release | [MVP PRD v1.0](docs/MVP.md) |
| Review service boundaries and contracts | [Implementation architecture](docs/Architecture.md) |
| Pick up the first engineering assignment | [Delivery plan](docs/Delivery.md) and [backlog](docs/Delivery_backlog.csv) |
| Review what OpenMAIC can already do | [Feasibility findings](docs/openmaic/README.md) |
| Browse the full collection | [Documentation index](docs/README.md) |

## How the platform fits together

```mermaid
flowchart TD
    A["Human-curated sources"] --> B["Private Course Factory"]
    B --> C["Review and versioned publication"]
    C --> D["Academy LMS"]
    D --> E["Lessons, practice and assessment"]
    D --> F["Optional paid tutor"]
    F --> G["OpenMAIC teaching adapter"]
    G --> H["Metered model gateway"]
```

The **Course Factory** works from a curator’s approved sources. The **LMS** owns enrolments, progress, assessment evidence and billing. **OpenMAIC** is being evaluated separately for authoring and for live tutoring. Ordinary study must remain available when AI services are offline.

## First engineering milestone

Use one manually authored Newton’s second law lesson to prove the package format, browser playback, two independent learner records and a budgeted tutor interaction. Verify the simulation through its actual controls. Record runtime evidence before expanding the catalogue.

See the [acceptance register](docs/Acceptance.csv) for the evidence required at each step.
