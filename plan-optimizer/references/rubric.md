# Implementation Plan Assessment Rubric

Use the following rubric to score each section of the proposed implementation plan. If any dimension scores less than "Satisfactory", the plan MUST be refined before execution.

| Assessment Criterion | Exemplary | Satisfactory | Needs Improvement |
| :--- | :--- | :--- | :--- |
| **Technical Traceability** | Every file change is linked to a specific, well-defined functional requirement. | Most changes are explained, but a few lack explicit connection to requirements. | Changes are proposed without clear reference to the initial task or spec. |
| **Procedural Granularity** | Tasks are decomposed into atomic, manageable steps (e.g., using "Least-to-Most" breakdown). | Tasks are generally broken down, but some steps are still too large or vague. | Tasks are described as "Implement feature" without sub-task breakdowns. |
| **Dependency Mapping** | Integration points and cross-cutting concerns are explicitly mapped and accommodated. | Dependencies are noted, but systemic side effects might be overlooked. | Unexpected side effects could occur because system interdependencies were ignored. |
| **Verification Rigor** | Each task includes a specific verification command (e.g., test command, script, or browser session instruction). | Verification steps exist but are generic (e.g., "test it"). | The plan lacks clear criteria for "done" or methods to prove correctness. |
| **Risk Assessment** | Potential failure modes, security risks (like adding new dependencies), and edge cases are identified and mitigated. | Basic risks are covered, but "happy path" assumptions remain. | The plan assumes a "happy path" and fails to account for errors, timeouts, or malware risks. |
