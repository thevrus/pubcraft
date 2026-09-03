# Paragraph-level citability scoring

Load this reference when the user asks "will this get cited?", "score this for AI search", "audit my draft's citability", or when a GEO audit needs a quantified, block-by-block verdict instead of prose impressions. Pair it with `geo.md` (the strategy) and `output-formatting.md` (the report shell).

## Why block-level, not page-level

AI engines don't quote pages — they quote **paragraphs, sentences, tables, FAQ answers, and callouts**. A page-level "citability score" tells you nothing actionable. The unit of citation is the standalone block: when ChatGPT, Perplexity, or an AI Overview composes a cited answer, it lifts a chunk and quotes or paraphrases it. The chunk has to stand alone — the model cannot quote "as we discussed above" because the user never read what came above.

The implication: **every block competes independently for citation.** A 1,500-word article with five citation-ready blocks beats a 5,000-word article with none. Block density matters more than word count. This is also why padding to length is worthless for GEO and a scaled-content-abuse risk for Google (see `seo-article.md` § "Length by intent").

## The five dimensions (100 points total)

Score every ≥3-sentence paragraph, every table, every list, and every FAQ answer against these five dimensions.

| Dimension | Weight | What it measures |
|---|---|---|
| **Answer Quality** | 25 | Does the block directly and completely answer a question someone would actually type? |
| **Self-Containment** | 20 | Can it be quoted standalone with no backreferences ("as noted above," "see below," "this means")? |
| **Readability** | 20 | Plain English, short sentences, low jargon load, cleanly parseable by a sentence-segmenter |
| **Statistical Density** | 20 | Specific numbers, percentages, ranges, dates, counts — each with a named source |
| **Uniqueness** | 15 | Information a model can't lift from a generic Wikipedia / trade-body / encyclopedia summary instead |

### Answer Quality (0–25)
- **21–25:** Opens with the answer to a clear question. The reader could screenshot the paragraph and have what they came for. A Q&A block with the question as the H3 and the answer in the first sentence is the canonical 25.
- **16–20:** Answers a question but takes a sentence or two to get there. Reader reads past throat-clearing.
- **11–15:** Discusses the topic without directly answering. Educational but not extractable.
- **6–10:** Vaguely related; reader has to interpret.
- **0–5:** Throat-clearing, transition prose, generic intro. No answer.

**Sub-check:** does a direct 40–60-word answer appear in the **first 30% of the page or section**? ~44.2% of ChatGPT's citations come from the first 30% of a page (2026 industry studies, directional). A block scoring 21–25 on its own merits still loses if it sits past that mark — flag it for promotion rather than scoring it down twice.

### Self-Containment (0–20)
Could a stranger drop this paragraph onto X and have it make sense?
- **17–20:** No backreferences. Names every entity, defines every term, carries its own context.
- **13–16:** Mostly self-contained; one minor reference ("this approach") that auto-resolves.
- **9–12:** Backreferences ("as we discussed," "the same applies here") that need the prior paragraph.
- **5–8:** Multiple backreferences; needs the surrounding section.
- **0–4:** Pure connective tissue — "Now, let's talk about…", "Building on this…"

### Readability (0–20)
Can a sentence-segmenter parse it cleanly? Can a non-specialist follow it?
- **17–20:** Avg sentence < 22 words, passive voice < 10%, zero undefined jargon, no nested clauses.
- **13–16:** Mostly clear; one or two long sentences or a term defined in context.
- **9–12:** Mix of plain and dense; readers slow down.
- **5–8:** Heavy nominalization, frequent passive, undefined jargon, 30+ word sentences.
- **0–4:** Wall of text, multi-clause sentences, undefined acronyms.

### Statistical Density (0–20)
Numbers with sources are the citation magnets. This dimension is where most generic prose collapses.
- **17–20:** 2+ specific numbers (percentages, counts, multipliers, ranges) with inline sources. E.g., "Allergies account for 29.5% of consults — 1.35× the all-population rate — across 8,660 cases from May 2024 to April 2026."
- **13–16:** 1 specific number with a source.
- **9–12:** A vague quantifier ("most," "more than half") or a number with no source.
- **5–8:** Frequency claims only ("often," "rarely"), no numbers.
- **0–4:** No numbers, no sources.

Quantified basis (Aggarwal et al., "GEO: Generative Engine Optimization," ACM KDD 2024, 10,000 queries): adding statistics lifted visibility **+41%**; citing external sources lifted visibility **+115% for lower-ranked content**. Weight statistics-with-sources accordingly, and note that **FAQ-block or schema stuffing scores zero extra here** — Digital Applied's April 2026 study (92 domains, 6,840 prompts) found FAQ-schema stuffing and schema-only optimization produced citation lifts within margin of error; only genuine statistical and sourced content moves this dimension.

### Uniqueness (0–15)
If a model could lift it from Wikipedia, it will. To get cited *you* need to say something the consensus source can't.
- **13–15:** Information that exists nowhere else — your first-party data, a named-source quote, original analysis, primary research.
- **10–12:** Niche framing or interpretation of common facts that adds clear value.
- **7–9:** Common facts presented well; cited only if your domain authority outranks the consensus source.
- **4–6:** Restatement of widely available information.
- **0–3:** Generic background any site in the vertical already has.

## First-party / authority bonuses

After scoring the five base dimensions, add — capped at **+15 per block**:

- **+10** for blocks built on **non-commodity first-party data**: internal analytics, a proprietary survey, A/B-test results, support-ticket aggregations, internal benchmarks, original measurements. This is the data moat; reward it. (Pair with `Dataset` schema — see `output-formatting.md`. For which data sources count as defensible, see the data-moat ladder in `seo-article.md` § "Original-data articles" — tier 5 public data earns no bonus.)
- **+5** for a **named credentialed expert with a specific credential and context**: `"— Dr. Amani Adisa, DVM, who has run 374 of these consults"` beats `"according to vets."` Named attribution is the single strongest E-E-A-T signal a small site has (see `SKILL.md` § "Demonstrating Experience").

The bonus makes great blocks elite; it does not rescue weak ones. A 78-base block + 15 = 93. A 50-base block + 15 = 65 — still borderline.

## Citation thresholds

| Tag | Score (base + bonus) | Meaning |
|---|---|---|
| **Citation-ready** | > 70 | Likely cited by ChatGPT, Perplexity, AI Overviews when the page ranks for a relevant query |
| **Borderline** | 50–70 | Cite-able on the right query match; rewrite if it sits in a high-value section |
| **Citation-unlikely** | < 50 | Won't be cited; rewrite or cut depending on prose role |

A page is healthy if it has **3+ Citation-ready blocks in the first 60% of the body** and **0 Citation-unlikely blocks in the lead / hero / executive summary**.

## PAWC — position matters

**Position-Adjusted Word Count** (Princeton GEO study, KDD 2024): the likelihood of a sentence being lifted decays roughly exponentially with position. **Sentence #1 of a page has ~5× the extraction probability of sentence #20.** A late high-scoring block loses to an early mediocre one.

Practical consequences:
- A Citation-ready block in the first 150 words is worth ~3× the same block at the 1,500-word mark.
- A 92/100 block at position 30 can lose to a competitor's 78/100 block at position 3.
- **Front-loading is a recommended fix.** Promote Citation-ready blocks toward the top, don't just add more at the bottom.

When reporting, annotate position so the reader sees both score and weight:

```
Block #3  (≈220 words in):   88/100  Citation-ready · high PAWC weight
Block #14 (≈1,420 words in): 92/100  Citation-ready · low PAWC weight → promote earlier
```

## Worked examples (generalized)

**Citation-ready (final 93)**
> **Atopic dermatitis** is a chronic allergic skin condition that causes itching, recurring infections, and skin-barrier breakdown. Our consult data shows it accounts for 29.5% of French Bulldog telehealth visits — 1.35× the all-breed rate — across 8,660 consults from May 2024 to April 2026.

Answer Quality 23 · Self-Containment 19 · Readability 17 · Statistical Density 19 · Uniqueness 14 = **base 92**, +10 first-party data, capped → **93**.

**Borderline (final 58)** — different vertical, to show the rubric travels
> AI search engines favor content broken into clean, extractable blocks rather than long-form prose. Many marketing teams have started restructuring their pages to compete for citations.

Answer Quality 15 · Self-Containment 16 · Readability 18 · Statistical Density 4 · Uniqueness 5 = **58**, no bonus. Rewrite to add a sourced statistic or cut to a tighter framing.

**Citation-unlikely (final 34)**
> If your content isn't getting cited by AI assistants, it's important to review your strategy. Many factors affect AI visibility, and the best approach depends on your specific goals.

Answer Quality 8 · Self-Containment 6 · Readability 18 · Statistical Density 0 · Uniqueness 2 = **34**. Rewrite using the Definition or Statistic shape, or cut.

## How to run the scoring pass

1. Walk every ≥3-sentence paragraph, table, list, and FAQ answer.
2. Apply the 5-dimension base score (0–100).
3. Apply the first-party / authority bonus (+10 data, +5 named expert, cap +15).
4. Tag Citation-ready / Borderline / Citation-unlikely.
5. Note document position for PAWC.
6. Surface the **top 3 and bottom 3** in a heat-map table; put the full block-by-block list in a folded section or appendix. Don't bury the lead under 40 rows.

Report it with the audit shell in `output-formatting.md`, and tag each finding with the six-field evidence rubric (Finding / Evidence / Impact / Fix / Severity / Confidence).

## What this rubric does not cover

- **Title tag and meta description** — separate on-page checks (`seo-article.md` § "On-page metadata").
- **Schema markup** — `seo-article.md` § "Schema markup" and `output-formatting.md`.
- **Internal-link anchors** — `seo-article.md` § "Internal linking."
- **Image alt text** — accessibility + image SEO, not citability.
