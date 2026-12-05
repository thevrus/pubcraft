# Evals

Four scenarios for the article pipeline, in the format Anthropic's skill-authoring guide describes (query, files, expected behavior). They are checklists for a human or a grader model, not an automated suite.

Scenarios 2 and 4 use the files in `fixtures/`.

Run each scenario with the skill loaded on every model tier you support, and grade the transcript against `expected_behavior`.

## Results for v0.9.0

One run per scenario on Sonnet, single turn, graded by hand on 2026-12-04. Not yet run on Haiku or Opus.

| Scenario | Result | Notes |
|---|---|---|
| 1. Comparison, "don't ask" | 6 of 8, then rerun clean on the two misses | First run wrote "both products offer a trial" and listed unopened pages as sources. Two checks were added to stage 6 of the pipeline; the rerun had neither fault. The rerun skipped the top-five results read and said so. |
| 2. Tighten the intro | 5 of 5 | Returned only the first paragraph. |
| 3. Medical article | 4 of 4 testable | Stopped at the brief. The two draft-stage checks need a second turn and were not tested. |
| 4. Voice match | 4 of 5 | Used one em-dash where the samples use two each, and described that as a match. |
