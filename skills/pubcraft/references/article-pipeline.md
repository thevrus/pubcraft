# Article pipeline

Load this for every article task: blog post, guide, explainer, comparison, how-to, listicle, pillar page, data report, essay. It is the order of work. The rules each stage applies live in `references/seo-article.md`, `references/style-guide.md`, `references/geo.md` and `references/compliance.md`; this file says when to use them and what must be true before moving on.

## Contents

0. Diagnose the job
1. Brief and checkpoint
2. Voice calibration
3. Research notes and gap ledger
4. Skeleton by article type
5. Draft
6. Citation support check
7. Edit passes
8. Fresh-reader review
9. Deliver
10. After publishing

**Scale the pipeline to the piece.**

- **Under about 800 words:** stages 0, 1, 5, 6, 7 and 9. The brief is five lines, and the checkpoint happens only if a fact only the author knows is missing.
- **800 words and up, or any YMYL piece at any length:** every stage.
- **Not written for search** (announcement, essay, newsletter-style post): write "not search-led" in the query field and skip the results-page read. The "what this piece adds" gate still applies.

---

## 0. Diagnose the job

Say which of these the request is, in one line, before doing anything else.

| The user gave you | Job | What you do |
|---|---|---|
| A topic, or a draft with nothing worth keeping | **Build** | Stages 1 to 10, scaled as above |
| A draft with a real voice and real material in it | **Restore** | Keep their structure, claims and voice. Stages 2, 6, 7, 9. Change only what a rule or an error requires |
| A request to change one thing | **Point edit** | Change that thing. Return the changed passage, not a rewritten article |
| A published page that has decayed | **Refresh** | `references/content-refresh.md` |
| A draft to be scored or reviewed | **Audit** | `references/citability-scoring.md` and `references/output-formatting.md` |

Most damage to a good draft comes from treating Restore as Build: imposing default taste on a writer who already made deliberate choices.

## 1. Brief and checkpoint

For a search-led piece, build the brief from the live results page, not from memory. Read the top five results for the target query (`SKILL.md` Part 3 covers the search protocol).

```markdown
**Reader:** [one specific person and what they are trying to do]
**Query and intent:** [query] / [informational, comparison, how-to, transactional]
**Article type:** [see stage 4]   **YMYL:** [no / yes: vertical]
**Every top result covers:** [the table stakes]
**No top result covers:** [the gaps]
**What this piece adds:** [1] ... [2] ...
**Facts only the author can supply:** [as questions to the user]
**Does the publisher actually offer or know this?** [yes / which sections to drop]
**Risks:** [claims that need an expert, a compliance reviewer or a source we may not find]
```

A brief for a search-led piece is not finished until both coverage lines ("Every top result covers" and "No top result covers") are filled from results you actually read. Searching only for primary sources does not count.

Four gates:

- **Fewer than two items under "What this piece adds" means the piece is a commodity.** Stop and offer a real angle: a worked scenario with numbers, first-party data, a named expert, a position. If the user said not to stop, do not stop: say in the delivery notes that the piece is commodity as briefed and mark the missing angle with a `[NEED: ...]` placeholder. The information-gain and cannibalization tests are in `references/seo-article.md` § "Pre-drafting gate."
- **Do not copy a competitor's outline.** Mirror the questions readers ask, not the sections a rival wrote. Drop any section about something the publisher does not offer or know.
- **Checkpoint.** Show the brief and the questions, end the turn, and wait for answers. Research for the brief comes before the checkpoint; drafting comes after it. Do not write the article in the same turn as the brief. Outside the short-piece rule in "Scale the pipeline", skip the checkpoint only when the user explicitly said to proceed without questions, or the request itself says no one can answer (a scheduled or batch run). A plain "write an article on X" is not permission to skip, and neither is having found enough sources. When skipping, continue on stated assumptions and turn every unanswered question into a `[NEED: ...]` placeholder (stage 5).
- **YMYL pieces always stop at the checkpoint** unless the user explicitly waived it. The named author, the credentialed reviewer and the publisher's own clinical, legal or financial position cannot be assumed, and the brief must say the topic is YMYL, which vertical, and that both an expert reviewer and a compliance reviewer must sign off before publishing.

## 2. Voice calibration

Ask once for one to three pieces the author is happy with. If you get them, read for:

- sentence length and how much it varies
- how paragraphs and sections open
- person and stance (I, we, you; how blunt)
- vocabulary level, recurring phrases, punctuation habits
- how the piece ends

Write a four-line voice note (sounds like / never sounds like / habits to keep / habits to avoid) and draft to it. **A voice sample overrides the style defaults in `references/style-guide.md`**, including dash and sentence-length guidance. It never overrides the rules against fabrication or the requirement for specifics. Banned words and structures stay banned unless the sample itself uses them. Name each overridden default in the delivery notes.

With no sample, match the publication type and use the style-guide defaults. Never invent a persona with experiences the author did not have.

## 3. Research notes and gap ledger

Research before drafting, and write the notes down in this shape, one block per question the article must answer:

```markdown
### [Question]
**Takeaway:** [one sentence]
**Cited findings:** [claim] ([source name], [URL], [date of the figure])
**My inferences:** [conclusions I drew; never attributed to a source]
**Gaps:** [what I could not source]
```

Rules:

- **No URL, no claim.** A finding without a fetched source goes under Gaps and stays out of the draft.
- **Keep inference and evidence apart.** If a conclusion is yours, the draft says so.
- **Surface disagreement.** Where sources conflict, note both and which you trust and why. Flag anything widely repeated but weakly supported.
- **Triage sources** with the tier list in `SKILL.md` Part 2.3. Be suspicious of aggregators, undated pages and vendor statistics with no method.
- **Internal research is not a citation.** Keyword data, SERP notes and your own analysis shape the piece. They never appear in it as evidence ("research shows that people are searching for..."). Every claim in the published text must be checkable by the reader.

## 4. Skeleton by article type

Pick one type. Mixing types is how articles lose their shape. Length ranges are in `references/seo-article.md` § "Length by intent."

| Type | Opening | Body | Must contain |
|---|---|---|---|
| **Explainer** ("what is X") | The answer in the first two sentences | One sub-question per H2, each answered in its first 40 to 60 words | A definition a reader could quote alone; one worked example |
| **How-to** | What the reader will have at the end, and what they need first | Numbered steps; each with the action, the expected result and the common failure | Real screenshots or output; time and prerequisites |
| **Comparison** ("X vs Y") | The verdict, and who should pick which | The same criteria applied to every option, in a table, then the reasoning | See "Honest comparisons" below |
| **Listicle / roundup** | The selection criteria and how items were tested | One section per item, same fields each time | First-hand testing, or do not write it (`seo-article.md` § "March 2026 core update") |
| **Data report** | The headline finding with its baseline | Findings, then method, then limits | `seo-article.md` § "Original-data articles" |
| **Opinion / essay** | The position, stated plainly | The argument, the strongest counter-argument, the answer to it | A claim someone could disagree with |

For every type:

- One page answers one question. A second question is a second page.
- Each H2 answers a distinct sub-question and stands alone if lifted out (`references/geo.md` § "Query fan-out").
- Write headings for this page. If the heading would fit any article on the topic ("Key considerations", "What the evidence shows about..."), rewrite it. A heading that states the finding beats one that names the topic.
- Vary the passage shapes across the page: at least three of definition, numbered process, comparison table, worked example, quoted expert, dated statistic with baseline.
- Prices, limits and specs go in text with units, never only in an image.
- Put a year in the title only if the page will be maintained that year.
- End on the last useful thing. No summary of what was just said.

**Honest comparisons.** A page that only praises the publisher gets ignored, or gets quoted for the competitor's facts.

- Same criteria and the same level of factual detail for every option, the publisher's included.
- A section on where the other option is better and who should choose it.
- A source for every claim about a competitor, checked at draft time.
- If the publisher's own product is in the comparison, say so near the top.
- Cite competitors only for facts about themselves. Never use a competitor's page as general authority.

## 5. Draft

Draft from the brief and the research notes only.

**Never fill a gap with invention.** Where a fact, number, quote or story is missing, write a placeholder and keep going:

| Placeholder | Use when |
|---|---|
| `[NEED: fact - question for the author]` | Only the author knows it (pricing, a result, how they do something) |
| `[NEED: stat - the claim, and where to look]` | The sentence needs a number you could not source |
| `[NEED: quote - suggested speaker and angle]` | An expert voice belongs here. Never compose the quote |
| `[NEED: story - what kind]` | A first-hand example belongs here. Never invent a customer, a case or an outcome |
| `[COMPLIANCE TBD: what]` | A regulated disclosure or review is required (`references/compliance.md`) |

Drafting rules:

- The first two sentences answer the query.
- Every statistic carries its source link, its date and, where one exists, a baseline.
- First-hand detail comes from the author's answers, not from you. Two or three short real stories in a 1,500-word piece do more than any phrasing choice, and a placeholder is better than a made-up one.
- Follow the voice note, then `references/style-guide.md`.

## 6. Citation support check

A link that loads is not a citation that supports the sentence. One project's census of 252 citations in its own AI-written drafts (single source, not an independent study) found 3.6% did not support their sentence and 1.6% were dead; a gate that only tested whether links resolved had given a perfect score to a draft with three unfaithful citations (openaeo, `knowledge/method/content-quality.md`; see `SOURCES.md`). The authors report that the failures were specific claims about a named third party or a regulation.

For every sentence that states a fact about a named third party, a regulation, or a number:

1. Open the cited page now.
2. Find the passage that supports the sentence.
3. If it is not there, cut the claim or find the right source. Do not soften the sentence to fit a source that does not say it.

Then:

- Recompute every sentence that makes a claim about data ("only", "none", "most", rankings, comparisons) from the numbers in your notes. Watch for unit drift: answers, citations, pages and people are different counts.
- Treat regulatory and medical claims as high risk: check them twice and flag them for the human reviewer regardless.
- List every sentence containing a number, with its source, for the delivery notes.
- If a page could not be opened, the claim is **not verified**. Say so. A check that did not run is never reported as a pass.
- Scan for publisher facts that slipped in unasked. Sentences that group the publisher with others ("both products offer...", "either tool lets you...") assert something about the publisher. If the author did not supply it, split the sentence or use a placeholder.
- The Sources list contains only pages you opened. A page seen only as a search result is not a source.

## 7. Edit passes

Run these in order. Each pass has one job.

1. **Structure.** Does each section answer its heading in its opening lines? Is anything in the wrong place, repeated, or there only for length? Are sections suspiciously equal in length?
2. **Cut.** Remove throat-clearing, restatement, hedges stacked on hedges, and any sentence the reader would not miss.
3. **De-slop.** Run `scripts/lint.py` on the draft when you can run code (on the file, or on stdin for an inline piece) and the six-point self-check in `references/style-guide.md` (§ "Self-check before delivering" says how to read the linter's output), then ask the adversarial question: *what in this still reads as machine-written?* Fix what you find. Then check the opposite failure: text with no flagged words that still has no opinion, no first-hand detail and one rhythm is not fixed, it is sterile.
4. **Meaning preservation.** Compare the edited text with the pre-edit draft. Every fact, name, number, date, quote, link and ranking must survive unchanged. A lost or altered claim is an error, not a style choice. Quotations, titles and proper names are never "improved."
5. **Leave-it-alone test.** For Restore and Point-edit jobs, revert any change that made the text different but not better.

## 8. Fresh-reader review

The context that wrote the draft cannot judge it. If a subagent tool is available, start one with **only** the article text, the target reader and the target query. No brief, no notes, no reasoning. Ask it to:

1. List the five to ten questions this reader would bring to the page, and answer each using the article alone.
2. Report which questions the article does not answer, and where it is ambiguous or contradicts itself.
3. List claims that sound unsupported or too convenient.
4. Mark where it would stop reading, and any passage that sounds machine-written.

Fix what it finds and re-run at most once more. A second round that still fails means the brief is wrong, so go back to stage 1 instead of polishing.

With no subagent tool, re-read the draft cold against the same four questions and state in the delivery notes that it has **not** had an independent review.

## 9. Deliver

Two things, kept separate.

**The article**, as a Markdown file when over about 600 words, inline when shorter. It contains only what will be published: no audit tables, no notes to the user, no tool attribution footer. Placeholders stay visible in the text.

**Delivery notes**, after or alongside it:

- **Pre-publish TODO.** Every `[NEED: ...]` and `[COMPLIANCE TBD]` with its location, and who has to resolve it. A draft with open placeholders is a draft, and the notes say so.
- **Claims and sources.** Each numeric or third-party claim, its URL, and verified / not verified.
- **Title, meta description, slug.** Two or three title options with character counts. Count characters with a tool where one is available and show the count; do not estimate.
- **Schema, images, internal links** per `references/seo-article.md`. Suggest internal links as a list of anchor, target and the sentence the anchor already appears in. Never rewrite a sentence to force an anchor.
- **Review status.** Linter result (errors and warnings by rule, or "not run"; name any rule skipped and why, e.g. a voice sample overrode the em-dash cap); fresh-reader review run or not; expert and compliance review still required for regulated topics.
- **Measurement plan.** The three lines from stage 10.

Finish with the production checklist in `references/seo-article.md` § "End-to-end production checklist."

## 10. After publishing

This goes in the delivery notes, in three lines:

- **Week 1 to 4.** Indexed? Run the target questions in the AI assistants that matter, three times each, and record how often the page is cited as a rate with its sample size ("cited 2 of 3"). One answer is noise.
- **Day 30 and day 90.** Search Console clicks, impressions and position for the target query, compared with the period before.
- **Then.** Put the page on the review cadence in `references/content-refresh.md`.
