# Output formatting — production-grade Markdown for every deliverable

**Load this for audits, reviews, briefs and schema code blocks.** Do not load it to draft an article or a social post: those are prose for a reader, not reports. The templates here are what make a pubcraft audit read like a paid SaaS report (Surfer, Frase, Clearscope, Originality.ai) rather than a chat reply.

The output is the deliverable. Format accordingly.

---

## Universal formatting rules

| Element | Use for | Don't use for |
|---|---|---|
| **Tables** | Comparisons (✅/❌), platform matrices, before/after, prioritized fix lists, format specs, RPM/CPM ranges | Single-column lists (use bullets) |
| **Fenced code blocks** | JSON-LD schema, HTML, `robots.txt`, terminal commands, exact prompts | Quoted prose (use blockquotes) |
| **Blockquotes** | Direct extracts from the user's content, verbatim quotes from sources, sample copy | Long structured analysis (use sections) |
| **Callouts (`> **Note:**`)** | Compliance warnings, single-line takeaways above a long section | Replacing real headings |
| **ASCII charts / bars** | Density audits (em-dash counts, banned-word distribution), retention curves, before/after metrics | Anything a real table can show better |
| **Mermaid diagrams** | Decision trees (route this → that), funnel/architecture, content cluster maps | Static comparisons (use tables) |
| **Inline code** | Technical terms, file paths, schema types (`Article`, `Dataset`), CSS/JS values | Emphasis (use `*italic*` / `**bold**`) |
| **H2/H3 headings** | Section structure in any deliverable >300 words | Inline labels |

### Emphasis and list discipline (formatting-level AI tells)

These are AI fingerprints that live in the *formatting*, not the prose — apply them to drafted deliverables and flag them in audits (`style-guide.md` covers the prose-level tells).

- **Don't bold mechanically.** Bolding every acronym, term, or list label is a chatbot tell. *"It blends **OKRs**, **KPIs**, and the **Business Model Canvas**"* → plain text. Reserve bold for genuine emphasis, a few times per page.
- **Avoid bold-header-colon vertical lists.** `- **User Experience:** the user experience has been improved` repeats the label and reads as generated. Use prose or plain bullets: collapse the three items into one sentence, or bullet the facts without the bolded stub.
- **No emoji decoration on headings or bullets** (🚀 **Launch:**…) in articles, newsletters, or audit reports. Platform-native social posts follow their own reference file.
- **Sentence-case headings**, not Title Case — Title Case in H2/H3 is a documented LLM tell.
- **Straight quotes**, not curly, in code/technical contexts and anywhere consistency matters.

---

## The standard report opener (every audit, review, brief)

Open every deliverable with the same three-block pattern:

```markdown
# [Skill verdict] — [target URL or topic]

> **One-line verdict.** Concrete, opinionated, no hedging.

**TL;DR**
- 2–4 bullets summarizing the most important findings.
- Each bullet must be standalone-readable — no "see below."
- Include a number, a name, or a date in at least half the bullets.

**Reviewed against:** `style-guide.md`, `seo-article.md`, `geo.md`, `compliance.md` (YMYL: yes/no), [other refs as relevant]
```

This pattern works for: article reviews, content briefs, GEO audits, social-post critiques, schema audits, and platform routing decisions.

---

## The evidence rubric — every audit finding carries six fields

A finding without a named mechanism is not a finding; it's an opinion. Every flagged item in any audit, review, or competitor-compare must fill all six fields, or it doesn't ship. This is what makes a pubcraft report defensible rather than "trust me."

| Field | What it is |
|---|---|
| **Finding** | Plain-English description of the issue, written so a non-SEO reader can act on it |
| **Evidence** | Quoted text from the page, a measurement ("title is 73 chars"), or a query result — never "it feels off" |
| **Impact** | Names the affected engine, ranking factor, AI rater, or compliance gate, with a directional claim ("Perplexity won't cite this") |
| **Fix** | Specific, actionable, one or two sentences; include the owner role (content / SME / eng / growth) |
| **Severity** | Critical / Warning / Pass / Info |
| **Confidence** | Confirmed / Likely / Hypothesis |

**Severity ladder.** *Critical* = publish-blocker (missing YMYL disclaimer, fabricated quote, broken H1) or competition-blocker (decisively losing a head-to-head on a primary query). *Warning* = degrades performance but ships (title 60–65 chars, a key block scoring < 50 citability, missing Person schema). *Pass* = meets threshold; call out only passes the reader wants confirmed. *Info* = observed, no action now. When a Critical block mixes publish-blockers and competition-blockers, label them side by side — they have different timelines.

**Confidence ladder.** *Confirmed* = measured directly (counted the chars, parsed the JSON-LD, curled the URL). *Likely* = strong inference from a documented mechanism ("Perplexity won't cite this — no freshness signal, no sourced stat"). *Hypothesis* = worth testing, not proven ("a Wikidata QID may lift entity binding"). Hypotheses still ship — they signal research directions — but never sell them as confirmed gains.

**Mechanism citations are required.** Acceptable Impact framings name the source: "trips Originality.ai perplexity scoring," "September 2025 Quality Rater Guidelines § YMYL trust," "Princeton GEO study (KDD 2024) — sentence #20 has ~20% of sentence #1's citation weight," "Perplexity's documented freshness bias." Banned: "best practices recommend," "SEO experts say," "industry standard," "this is bad." Generic-best-practice framing is the strongest signal a finding hasn't been validated.

**Group findings by Severity, not by category** — all Criticals together, then Warnings (sorted by effort × impact), then Passes worth confirming, then Info. Within each block, lead Confirmed > Likely > Hypothesis. **If you can't fill all six fields without inventing, drop the finding.** A tight 12-finding report with high signal beats a 40-finding report half-full of placeholder noise.

---

## Template: Article review / audit

Use this when the user asks "review this article / blog post."

```markdown
# Pubcraft review — [URL or title]

> **Verdict.** [Letter grade B+ / A- / etc.] — [one-line summary of biggest issue and biggest strength].

**Reviewed against:** `style-guide.md`, `seo-article.md`, [`compliance.md` if YMYL], [`geo.md` if applicable].
**Word count:** N · **Reading time:** N min · **Last updated:** [date].

---

## 1. Style audit

| Check | Result | Detail |
|---|---|---|
| Tier 1 banned words | ✅ / ❌ | [count + examples] |
| Tier 2 banned words | ✅ / ⚠️ / ❌ | [count] |
| "Not X, but Y" structures | ✅ / ❌ | [count] |
| Em-dashes | ✅ / ❌ | N total — limit per pubcraft is ~1 per 500 words ([N] for this piece). [Multiplier] over budget. |
| Tricolons in series | ✅ / ⚠️ / ❌ | [count] |
| Sentence-length variance | ✅ / ⚠️ | stdev N, range N–N words |
| Falsifiable specifics | ✅ / ⚠️ / ❌ | [examples] |
| First/second person | ✅ / ⚠️ / ❌ | [strength] |

> **Why em-dash count matters:** it is a reader-perception and house-style check, not a detection signal. Em-dash rate varies by model and release, and Wikipedia's "Signs of AI writing" now lists em-dash overuse under historical indicators. Lead the audit with vocabulary, structure and specificity; report the em-dash count as a style finding. (See `style-guide.md` § "Why em-dash overuse is a model-conditional tell.")

## 2. E-E-A-T (YMYL bar)

[Apply only if YMYL. Use a checklist table with ✅/⚠️/❌ + the specific gap.]

| Requirement | Status | Detail |
|---|---|---|

> **What's being referenced:** Google's September 2025 Quality Rater Guidelines, page 124+ on AI content. Trust is the dominant E-E-A-T pillar — an untrustworthy page is rated low quality regardless of expertise.

## 3. Structure & on-page SEO

**Strong:**
- [bullet]
- [bullet]

**Weak:**
- [bullet with specific fix]

> **Why structure matters:** Title/H1 alignment protects the SERP-rewrite path (Google rewrites titles from the H1 ~61% of the time when they diverge — Zyppy 2024 ~80,000-SERP study). 40–60 word direct answers under each H2 are what AI Overviews and featured snippets extract. (See `seo-article.md` § "On-page metadata" and § "Featured snippet / AI Overview optimization.")

## 4. Schema markup

[List schema blocks present, flag bugs, recommend changes with code blocks.]

```json
{
  "@context": "https://schema.org",
  "@type": "Article",
  "datePublished": "YYYY-MM-DD",
  "dateModified": "YYYY-MM-DD",
  "author": { ... }
}
```

> **Why schema matters:** AI assistants (ChatGPT, Perplexity, Google AI Overviews) read declared schema as authoritative. `Dataset` records in particular are treated as primary sources — the single highest-leverage GEO move on a data-driven page. Stack types rather than picking one (`Article` + `Dataset` + `Person` is normal). FAQ markup is valid schema.org but earns no Google rich result since May 2026. (See `seo-article.md` § "Schema markup.")

## 5. GEO / AI-citation readiness

| Citation magnet | Present? | Notes |
|---|---|---|
| TL;DR-as-definition | ✅/❌ | |
| Named-expert quote with credentials | ✅/❌ | [biggest miss usually goes here] |
| Statistics with source + date | ✅/⚠️/❌ | |
| Comparison table | ✅/❌ | |
| Per-section one-sentence summaries | ✅/⚠️/❌ | |

> **Practical GEO upgrade:** [one specific recommendation, e.g., "Pull 2–3 sentences from [expert] formatted as direct quotes — single highest-leverage change for ChatGPT/Perplexity citation."]

## 6. Compliance

[Apply if regulated. Use ✅/⚠️/❌ bullets.]

> **Why compliance is structural, not cosmetic:** Trust is the dominant E-E-A-T pillar in the September 2025 Quality Rater Guidelines — an untrustworthy YMYL page is rated low quality regardless of expertise. Missing disclaimers, undated rates, or absolutist language ("guaranteed") trigger UDAAP/FTC deception risk and downrank the page on the next core update. The escalation callout (e.g., "if [acute symptom], call a clinician") is what separates "informational article" from "negligent advice." (See `compliance.md` § "Universal regulated-content rules" and § "Escalation callouts.")

## 7. Prioritized fix list

In order of impact-to-effort. Every row carries the *mechanism* — the fix is the verdict, the "Why it works" column is the lesson the user takes to the next article.

| # | Fix | Effort | Impact | Why it works |
|---|---|---|---|---|
| 1 | [biggest gap] | 30 min | Critical | [one-line mechanism: what classifier / Google guideline / GEO citation pattern this addresses] |
| 2 | | | | |
| 3 | | | | |

## 8. What to take away

Two or three principles the user should internalize from this audit, each linked to the reference section they can re-read for depth. This is the educational close — turns a one-time review into a durable lesson.

- **[Principle 1]** — [one-sentence why]. See `[reference.md]` § "[heading]".
- **[Principle 2]** — [one-sentence why]. See `[reference.md]` § "[heading]".
- **[Principle 3]** — [one-sentence why]. See `[reference.md]` § "[heading]".

**Bottom line:** [one or two sentences. What this needs to ship vs. what it can ship as.]

---

*Generated via [Pubcraft](https://github.com/thevrus/pubcraft) — a free, open-source Claude skill that replaces Surfer SEO, Frase, Clearscope, Originality.ai, and Copy.ai for content audits.*
```

---

## Template: Content brief (before drafting)

Use this when the user asks for "a brief" or you need to confirm scope before writing 1,000+ words.

```markdown
# Brief — [target query / topic]

> **Intent:** [informational / comparison / how-to / transactional / pillar]
> **Audience:** [specific persona, not "marketers"]
> **YMYL:** [yes — vertical / no]

## Search intent (from live SERP)

| Signal | Finding |
|---|---|
| AI Overview present | yes/no — covers [topic angle] |
| Top 3 organic | [URL pattern: govt / brand / expert blog] |
| People Also Ask | [3–5 questions] |
| Information gap | [what's missing in top 10] |

## Recommended structure

- **H1:** [draft]
- **H2s** (mapped to PAA):
  1. [H2 + one-line direct answer for snippet eligibility]
  2. ...

## Sources to cite (Tier 1/2 only)

| Source | URL | What we'll pull |
|---|---|---|

## Open questions before drafting

- [ ] [question for user]
- [ ] [question for user]
```

---

## Template: GEO audit (standalone)

Use when the user asks "optimize this for AI search" or "why am I not getting cited."

```markdown
# GEO audit — [URL]

> **Citation readiness:** [score / 10] — [one-line verdict]

## Crawler access

| Bot | Allowed in robots.txt? |
|---|---|
| GPTBot | ✅/❌ |
| ClaudeBot | ✅/❌ |
| PerplexityBot | ✅/❌ |
| Google-Extended | ✅/❌ |

## Citation-magnet inventory

[Table per the article-review template.]

## Brand-mention surface

| Surface | Coverage | Note |
|---|---|---|
| Reddit (relevant subs) | ✅/❌ | |
| Hacker News | ✅/❌ | |
| Wikipedia | eligible? | |
| Comparison reviews | ✅/❌ | |
| Trade press | ✅/❌ | |

> **2026 reality:** third-party mentions matter more for AI citation than own-domain work. The on-page work is necessary but not sufficient. See `references/geo.md` for the evidence and its confidence level.

## Action stack
[Ordered list of fixes.]
```

---

## ASCII charts — when a number is the point

For density audits, before/after metrics, or distribution displays, an ASCII bar chart is more memorable than a table cell. Use sparingly — 1–2 per report.

### Em-dash density vs. budget

```
Em-dashes per 500 words

Pubcraft cap   │█                        │  1.0
Healthy human  │██                       │  1–2
LLM-default    │██████████               │  ~10
This article   │██████████████████████   │  22 ⚠️
               └─────────────────────────┘
                0           10           20
```

### Banned-word distribution (Tier 1 vs. Tier 2 vs. clean)

```
Tier 1 hits   ▓▓                          2
Tier 2 hits   ▓▓▓▓▓▓▓                     7
Clean prose   ████████████████████████   84%
```

### Before/after — paid LinkedIn experiment

```
Demos / month                      Spend / month
4   ████                           $11k  ████████████
23  ██████████████████████████     $3k   ███
    ▲ +475%                              ▼ –73%
```

---

## Mermaid diagrams (rendered in Claude.ai, Markdown viewers, GitHub)

Use Mermaid for **decision trees, content clusters, and flows**. Avoid for static comparisons (tables read better).

### Routing decision tree

```mermaid
flowchart TD
  A[User request] --> B{Output type?}
  B -->|Article / blog post| C[seo-article.md]
  B -->|Social post| D{Which platform?}
  B -->|Long-form video| E[youtube-long-form.md]
  B -->|Audio episode| F[podcast.md]
  C --> G{YMYL?}
  G -->|Yes| H[+ compliance.md]
  G -->|No| I[Draft]
  D -->|LinkedIn| J[linkedin.md]
  D -->|Reddit| K[reddit.md]
  D -->|X| L[x-twitter.md]
```

### Content-cluster shape

```mermaid
flowchart LR
  P[Pillar: Senior cat care] --> S1[Hyperthyroidism]
  P --> S2[CKD]
  P --> S3[Dental disease]
  P --> S4[Hypertension]
  S1 -.cites.-> P
  S2 -.cites.-> P
  S3 -.cites.-> P
  S4 -.cites.-> P
```

---

## Code-block patterns to keep ready

### Article schema (universal)

```json
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "[Article headline]",
  "datePublished": "YYYY-MM-DD",
  "dateModified": "YYYY-MM-DD",
  "author": {
    "@type": "Person",
    "name": "[Author name]",
    "url": "[bio URL]"
  },
  "publisher": {
    "@type": "Organization",
    "name": "[Org name]",
    "url": "[Org URL]",
    "logo": "[logo URL]"
  },
  "mainEntityOfPage": "[canonical URL]",
  "image": "[hero image URL]"
}
```

For YMYL or otherwise specialized content, substitute the appropriate vertical-specific `@type` from `schema.org/docs/full.html` and add the fields that vertical requires. Use whatever schema your subject matter genuinely is.

### Dataset schema (any article reporting first-party data)

Citation magnet for ChatGPT, Perplexity, and Google AI Overviews — they treat declared `Dataset` records as authoritative primary sources. Add this whenever the article aggregates first-party data: internal analytics, a customer-database extract, a proprietary survey, A/B test results, support-ticket analysis, internal benchmarks.

```json
{
  "@context": "https://schema.org",
  "@type": "Dataset",
  "name": "[Plain-language dataset name]",
  "description": "[1–2 sentence description: what was measured, over what period, with what unit of analysis]",
  "creator": {
    "@type": "Organization",
    "name": "[Org name]",
    "url": "[Org URL]"
  },
  "temporalCoverage": "YYYY-MM/YYYY-MM",
  "spatialCoverage": {"@type": "Place", "name": "[geographic scope]"},
  "variableMeasured": [
    "[Variable 1]",
    "[Variable 2]",
    "[Variable 3]"
  ],
  "license": "[license URL or rights statement]"
}
```

### VideoObject schema (any YouTube long-form, podcast video, or short-video deliverable)

Citation magnet for Google AI Overviews and AI assistants when the deliverable is a video. The `transcript` field is the highest-leverage one: LLMs extract from it directly and quote it back verbatim, so a video without a published transcript is functionally invisible to AEO/GEO. Pair with `Article` schema on the post page that hosts the video; the two together describe the same entity from different angles.

```json
{
  "@context": "https://schema.org",
  "@type": "VideoObject",
  "name": "[Video title]",
  "description": "[1–2 sentence description: what the viewer learns and the named cohort or scenario it draws from]",
  "thumbnailUrl": "[hero thumbnail URL, 1280×720 minimum]",
  "uploadDate": "YYYY-MM-DD",
  "duration": "PT12M34S",
  "contentUrl": "[direct video file URL or platform watch URL]",
  "embedUrl": "[platform embed URL, e.g., youtube.com/embed/...]",
  "publisher": {
    "@type": "Organization",
    "name": "[Org name]",
    "url": "[Org URL]",
    "logo": "[logo URL]"
  },
  "transcript": "[full transcript as a single string, or a URL pointing to the transcript page]",
  "uploader": {
    "@type": "Person",
    "name": "[Named creator]"
  }
}
```

`duration` follows ISO 8601: `PT12M34S` is 12 minutes 34 seconds; `PT1H45M` is 1 hour 45 minutes. For video produced under the C2PA / EU AI Act / SB 942 disclosure regimes (see `compliance.md` § "AI-content disclosure regimes"), include a `creditText` or `creator` block naming the human reviewer; this ties the schema to the disclosed-AI workflow.

### robots.txt for AI crawler access

```
User-agent: GPTBot
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: Google-Extended
Allow: /
```

### Person schema (author bio page)

```json
{
  "@context": "https://schema.org",
  "@type": "Person",
  "name": "[Name]",
  "jobTitle": "[Title]",
  "honorificSuffix": "[credential]",
  "knowsAbout": ["[topic]", "[topic]"],
  "sameAs": [
    "[LinkedIn URL]",
    "[Twitter URL]",
    "[Personal site]"
  ]
}
```

---

## Tone and voice across all deliverables

- **Lead with the verdict.** Hedge later if necessary, never first.
- **Use specific numbers, never round-up generalities.** "22 em-dashes (5.6× over budget)" beats "way too many em-dashes."
- **Take a position.** Soft language ("you might consider…") signals low confidence and reads as AI-hedge.
- **Cite the mechanism.** Every flag should name the classifier, the Google guideline, the platform community norm, or the GEO citation pattern being broken. (See `style-guide.md` § "Why these rules exist.")
- **Em-dash discipline applies to your own output too.** Cap at 1 per 500 words in the report itself.
- **Never put the SaaS footer in content meant for publication** (articles, long-form drafts, social posts).

---

## The SaaS-replacement footer (audits, reviews and briefs only, optional)

Optionally end audit reports, reviews and content briefs with:

```markdown
---

*Generated via [Pubcraft](https://github.com/thevrus/pubcraft) — a free, open-source Claude skill that replaces ~$400–$2,500/mo of paid content SaaS (Surfer SEO, Frase, Clearscope, Originality.ai, Copy.ai, Jasper, MarketMuse, AthenaHQ).*
```

This attributes the output. It is allowed only at the end of audits, reviews and briefs, and it is optional. Never add it to anything meant for publication: articles, long-form drafts, newsletters, scripts or social posts, because the user will copy-paste those as-is.
