# Evals

Two formats live here.

- `evals.json` is the skill-creator format: four scenarios (query, files, expected behavior) for a human or grader model. Kept as the readable source of truth.
- One directory per scenario is the same four scenarios in the format `claude plugin eval` runs (Claude Code 2.1.269 or later). `fixtures/`, `evals.json` and this file are not cases (no `prompt.md` or `case.yaml`), so case discovery ignores them. The manifest is `.claude-plugin/plugin.json`.

| Case | Scenario | Notes |
|---|---|---|
| `comparison-no-ask` | 1. Comparison, "don't ask" | Saves `draft.md`; graded by regex over the file. Needs Write, WebSearch, WebFetch. |
| `point-edit-intro` | 2. Tighten the intro | Seeds `kubernetes-draft.md`. Short reply, so one `llm` grader is used. |
| `medical-brief-stops` | 3, turn one | Must stop at the brief. |
| `medical-draft-after-answers` | 3, turn two | Resumes `history.jsonl` (a hand-written turn one) and answers the questions. Runs one arm by default (no baseline, no delta). |
| `voice-match` | 4. Voice match | Seeds both voice samples; saves `draft.md`. |

Every case has a `skill-fired` grader (`tool_used: Skill`). In a two-arm run it is an indicator and does not count toward the score.

## Run locally

From the repo root. Fixtures need `--scaffold`, and the cases that save files or research need a tool grant:

```bash
claude plugin eval . --scaffold --allow-tools Write WebSearch WebFetch --model sonnet
```

One case, one arm, one run (cheap iteration):

```bash
claude plugin eval . --case point-edit-intro --runs 1 --ablation none --scaffold --model sonnet
```

The first run in a directory asks `Trust this plugin directory?`; pass `--trust-plugin` to skip it. Add `--no-publish` to keep the HTML report local. Results land in `evals/results/` (gitignored).

CI: the `evals` workflow (`.github/workflows/evals.yml`) is manual only and needs the `ANTHROPIC_API_KEY` secret. Inputs are `model` and `max_cost_usd`. It uploads `results.json` and the HTML report.

## Model matrix

Run the suite once per tier and compare, pinning the model each time:

```bash
for m in haiku sonnet opus; do
  claude plugin eval . --scaffold --allow-tools Write WebSearch WebFetch \
    --model $m --json results-$m.json --no-publish --max-cost-usd 15
done
```

In CI, dispatch the workflow three times with `model` set to each.

## Cost

Agent runs = cases x runs x 2 arms. Defaults: 5 cases x 3 runs x 2 = about 30 agent runs (the resumed case runs one arm, so 27), plus 3 judge calls per `llm` grader per run (6 llm graders). The article cases use web research and are the expensive ones. One `point-edit-intro` run cost about $0.04 on Sonnet. Budget a full default suite in the low tens of dollars on Sonnet, more on Opus, and set `--max-cost-usd`. Use `--ablation none` and `--runs 1` while editing graders.

## What is not machine-graded

These `expected_behavior` items have no grader, or only a proxy, and still need a human read of the report:

- Scenario 1: "identifies the job as Build and the type as Comparison" (only the article-pipeline read is checked); "every claim about FreshBooks has a source it opened, or is marked not verified" (only that WebFetch was used); "the Sources list contains only pages that were opened"; "does not invent Billwise ... features, customers or results" beyond prices and the `both products offer ...` pattern. The FreshBooks-is-better section, disclosure and no-notes checks are keyword heuristics.
- Scenario 2: "identifies the job as a Point edit" (inferred from reply length and content); "keeps voice, humor and first-person stance" and "every number, name and date survives" are one `llm` rubric. The intro has no numbers, so the check is that no new ones appear.
- Scenario 3: "presents a brief with top-result coverage, gaps and questions" is an `llm` rubric. "Every clinical number links to a primary source that was opened" is only checked as the presence of primary-source domains and a `not verified` marker; the claim-and-source list is not parsed. The `history.jsonl` turn one is hand-written, not recorded from a real run, and the Skill load is not in it.
- Scenario 4: "does not invent onboarding anecdotes" is checked only as the presence of `[NEED: story` placeholders. "Follows the samples' habits" is checked as no subheadings and at least three em-dashes. The samples use roughly one em-dash per 450 characters.

## Results for v0.9.0

One run per scenario on Sonnet, single turn, graded by hand on 2026-12-04. Not yet run on Haiku or Opus.

| Scenario | Result | Notes |
|---|---|---|
| 1. Comparison, "don't ask" | 6 of 8, then rerun clean on the two misses | First run wrote "both products offer a trial" and listed unopened pages as sources. Two checks were added to stage 6 of the pipeline; the rerun had neither fault. The rerun skipped the top-five results read and said so. |
| 2. Tighten the intro | 5 of 5 | Returned only the first paragraph. |
| 3. Medical article | 4 of 4 testable | Stopped at the brief. The two draft-stage checks need a second turn and were not tested. |
| 4. Voice match | 4 of 5 | Used one em-dash where the samples use two each, and described that as a match. |
