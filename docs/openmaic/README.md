# OpenMAIC feasibility review

**Decision** — evaluate [OpenMAIC](https://github.com/THU-MAIC/OpenMAIC/tree/369324ce14bff7aa48adfd15cb65eb6a2fcf8927) separately for classroom authoring and paid live teaching. The academy owns enrolment, progress, assessment and billing.

The first feasibility study tested authoring, deployment and simulation generation. Its initial recommendation favoured private production. The [current architecture](../Architecture.md) also evaluates the live teaching engine. This public summary contains the reviewed findings.

| Test | Reviewed status | Evidence and limitation |
|---|---|---|
| T01 | Passed locally | Development instance started with PostgreSQL. Production deployment remains open. |
| T02 | Passed locally | Seven scenes generated in 1,601.8 seconds after disabling model thinking. This single run is not a throughput estimate. |
| T03 | Partial | Unchanged connection counts cannot establish zero model requests. Exercise the full lesson with inference blocked. |
| T04 | Outstanding | Test HTML and archive export, clean offline replay, grading and reimport. |
| T05 | Partial | Generation of one slide does not prove independent classroom rendering. |
| T06 | Partial | 284 upstream tests passed. Verify two authenticated learners across devices. |
| T07 | Partial | Source inspection identified model calls. A live, bounded, attributable tutor turn remains unproven. |
| T08 | Partial | Extracted formulas passed. The first widget cannot reach 50 N. The second cannot reach 0 N. Test the actual controls. |
| T09 | Outstanding | Demonstrate release pinning, intervention and migration without losing prior evidence. |

Next, implement [W01–W05](../Delivery.md) using synthetic accounts and a manual lesson. Keep source inspection, mocked responses and observed runtime results distinguishable.

## Reproduction plan

1. Check out the pinned upstream revision in an isolated test environment. Follow the upstream prerequisites and use synthetic accounts, a test database and a model endpoint with a bounded test budget.
2. Request a lesson on Newton’s second law with a variable mass, adjustable force, worked example and quiz. Record model calls, scene count and elapsed time. Compare default and reduced reasoning settings when supported.
3. Exercise the full lesson in a clean browser with inference blocked. Verify export and reimport. Record the result separately for playback, quizzes, interactive controls and saved state.
4. Run the independent tutoring and payment checks from the delivery plan before adopting a runtime. Keep credentials, deployment details and raw traces private.

See the [pinned source references and teaching contract](../Architecture.md) and the [release acceptance register](../Acceptance.csv).
