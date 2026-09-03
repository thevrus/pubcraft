# Head-to-head competitor compare

Load this reference when the user passes their page (or draft) plus 1–3 competitor URLs and asks "how do I outrank X", "why does [competitor] get cited and we don't", "what are they doing that we aren't", or "compare this against [competitor]". Pair it with `citability-scoring.md` (the scoring instrument) and `geo.md` (the per-engine weights).

## Why head-to-head, not benchmarking

Benchmarking ("you score 72/100, the industry average is 58") is useless — there is no "average" citation slot. **AI engines pick one source per citation slot per answer.** There's the page that gets cited and the pages that don't. Head-to-head tells you exactly what to fix: "for the query *most common Frenchie health problems*, your lead scores 88 vs. their 64 — you win ChatGPT here. But their FAQ block scores 91 vs. your 71 — they win Perplexity for *how to manage Frenchie allergies*."

## Inputs

- **Your URL or draft** — required.
- **1–3 competitor URLs** — the pages actually ranking or getting cited for the target query.
- **Target query** — optional but it sharpens everything. Without it, infer 2–3 queries from the H1, title, and first paragraph, then confirm with the user before running the comparison.

For 4+ competitors, pick the top 3 and run a second pass. More than three head-to-heads in one report blunts actionability.

## Methodology

### Step A — Audit each page independently
Run the citability-scoring pass (`citability-scoring.md`) and the style/structure/schema checks on **each** URL, yours and every competitor, the same way. Output: N+1 individual audit summaries.

### Step B — Per-section head-to-head table
Align analogous sections across pages. Where a section exists on only one side, mark `n/a` — the absence is itself a finding (a gap you have, or a defensible advantage they lack).

| Section / topic | You | [Competitor 1] | [Competitor 2] | Winner | Margin |
|---|---|---|---|---|---|
| Lead paragraph | 88 (Citation-ready) | 64 (Borderline) | 71 (Citation-ready, narrow) | You | +17 |
| Top conditions table | 92 (Citation-ready) | 58 (Borderline) | n/a | You | +34 |
| Treatment options | 65 (Borderline) | 79 (Citation-ready) | 66 (Borderline) | Comp 1 | −14 |
| FAQ block | 71 (Citation-ready) | 91 (Citation-ready) | 62 (Borderline) | Comp 1 | −20 |
| Expert attribution | 88 (named expert) | 41 ("experts say") | 38 (none) | You | +47 |

### Step C — Per-engine head-to-head (the executive view)
Roll section scores up into per-engine winners. Weight by each engine's documented factor preferences (`geo.md` § "Per-model factor weights"): Claude weights Trust + source citations; Perplexity weights freshness + statistics; Grok weights technical performance; Google AI Mode weights localization.

| Engine | You | [Comp 1] | [Comp 2] | Likely winner |
|---|---|---|---|---|
| ChatGPT | 4/5 | 3/5 | 2/5 | You |
| Perplexity | 3/5 | 4/5 | 3/5 | Comp 1 |
| Claude | 5/5 | 2/5 | 2/5 | You (decisive) |
| Google AI Overviews | 3/5 | 4/5 | 3/5 | Comp 1 |
| Gemini | 3/5 | 3/5 | 3/5 | Tied |

The reader sees at a glance which engines they win and which they lose. The win-conditions block then names the moves to flip the losses.

### Step D — Where you win (defensible advantages)
Section by section, name where you lead **and why it's defensible**:
- **Lead paragraph (+17):** opens with a sourced statistic and sample size; the competitor opens with "X are prone to many issues" — no number, no source. *Defense: they can't get this stat; only you have the first-party data.*
- **Expert attribution (+47):** you quote a named expert with a credential and context; they use "according to experts." *Defense: a named-expert roster + Person schema is a multi-year investment.*

### Step E — Where you lose (specific gaps)
Section by section, name the gap concretely — not "their content is better":
- **FAQ block (−20):** their FAQ has 12 questions with 80-word answers built from PAA/fan-out; yours has 5 questions, 30-word answers. Gap: 7 missing questions, answers below Perplexity's extraction threshold. (Schema presence is not the gap — FAQPage schema earns no SERP feature since May 2026 and Digital Applied's April 2026 study found schema-only optimization moves nothing; the gap is content depth.)
- **Internal links (−estimated):** they link 18 related articles in-body; you have 0. Gap: zero topical-cluster signal.

### Step F — Win-conditions block (the punchline)
3–7 specific moves that flip head-to-head outcomes, highest-leverage first. Each move carries six fields:

```
### Win condition 1: Expand the FAQ to 12 questions, each ~80 words, built from PAA/fan-out
- Affects:  FAQ block; Perplexity and Google AIO readiness
- Flips:    Perplexity head-to-head (currently −20); halves the AIO gap
- Why:      Perplexity extracts Q&A pairs directly; 80-word answers clear its extraction
            threshold. FAQPage schema is not the lever — Google dropped FAQ rich results
            from Search May 7, 2026, and schema-only optimization is documented to move
            nothing (Digital Applied, April 2026). The content itself, not the markup, is
            what gets extracted.
- Effort:   medium (7 new PAA-mined Q&A pairs)
- Owner:    content (write) + SME (review)
```

Build the FAQ questions from People-Also-Ask on the target query, never invented prompts (`seo-article.md` § "Schema markup").

### Step G — AI answer-layer audit
Run the target query (and 2–3 close fan-out variants) through ChatGPT, Perplexity, Google AI Overviews, and Google AI Mode directly. Log which of the compared URLs actually gets cited on each surface, and reverse-engineer the exact passage the engine pulled — this confirms (or corrects) the per-engine head-to-head table built from the scoring rubric alone, since the rubric predicts citability but this step observes it. See `geo.md` § "Answer-layer audit."

### Step H — Defend-the-wins block (often forgotten)
Remind the user what NOT to dilute, so an editor doesn't "smooth out" the sourced statistic in a later pass and lose the citation advantage:

```
### Defend-the-wins
- Sourced lead paragraph with the first-party statistic — strongest defensible move.
  If edited later, the statistic and sample size MUST stay.
- Named-expert attribution with context — the E-E-A-T moat. Don't downgrade to "a source said."
- First-party data table — format may change; the proprietary numbers must remain.
```

## Output structure

The competitor-compare report has seven parts, in this order:
1. **Inputs** — your URL, each competitor URL, target query.
2. **Per-engine head-to-head** (executive view).
3. **Per-section head-to-head** (detailed view).
4. **Where you win** (defensible advantages, with reasons).
5. **Where you lose** (specific gaps, with reasons).
6. **AI answer-layer audit** (observed citations vs. predicted).
7. **Win-conditions block** (3–7 prioritized moves) + Defend-the-wins reminder.

With multiple competitors, show one column per competitor — never average them. The question is "who specifically beats us where," not "what's the field average."

## Common pitfalls

- **Treating "they wrote more" as a gap.** Word count is not citability. A 5,000-word page with 0 Citation-ready blocks loses to a 1,500-word page with 5.
- **Trying to win every engine with one fix.** Engines weight differently; a freshness fix helps Perplexity but not Claude. Prioritize by which engine matters most for the query's commercial intent.
- **Telling the user to copy the competitor's structure verbatim.** That's a race to the bottom. Match the *format* (FAQ, table, comparison); beat them on the *data only you have*.
- **Ignoring defend-the-wins.** The editor who "improves" your lead by turning the stat into prose hands the citation back to the competitor.

## Out of scope

Backlink comparison, estimated-traffic comparison, and paid-search head-to-head all need third-party tools (Ahrefs/Semrush/GSC) and sit outside this skill. State that plainly rather than estimating.
