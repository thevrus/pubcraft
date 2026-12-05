# Content refresh & republish

Load this reference when the user wants to update an existing article, recover decayed rankings, refresh a hub for a new year, or decide whether to update-in-place vs. republish at a new URL. Refreshing is among the highest-ROI moves on a content site in 2026 — both for Google rank and for AI-assistant citations — because freshness is now an aggressive ranking signal across every retrieval layer.

## Why this matters

Three converging pressures make refresh the dominant on-site investment for established sites:

1. **Google's freshness weighting tightened with the March 2026 core update.** Pages with stale `dateModified` on time-sensitive queries lost visibility even when content was structurally strong. Sites that updated articles with real changes (not date-only touches) saw 15–25% organic visibility gains across the same window that gutted thin affiliate content (see `SOURCES.md` § 1).
2. **AI assistants disproportionately prefer fresh content.** Perplexity weights freshness heavily and re-indexes near-daily; ChatGPT Search (hybrid index; re-ranks on dateModified); Google AI Overviews favor pages with recent updates. A 2025 page that hasn't been touched is structurally disadvantaged versus a 2026-stamped competitor saying the same thing (see `references/geo.md`).
3. **"Lipstick refresh" is now actively penalized.** Date-only changes — bumping `dateModified` without changing the content — get flagged by Google's helpful-content framework as deceptive freshness. The system looks for *real* content delta: new sections, replaced statistics, updated tables, revised conclusions. A bumped date on unchanged prose can move the page *down*, not up.

The implication: refresh is real work. Done well, it compounds rankings and citations on pages you've already paid to research and rank. Done lazily, it's worse than leaving the article alone.

## Triage — which articles to refresh first

Not every article is worth refreshing. Sort the catalog by ROI before touching anything.

**High priority (refresh first):**

- Articles that ranked in positions 4–15 in the past 90 days. The economics: a page at #7 takes far less work to reach #3 than a new draft takes to crack the top 10.
- Articles with traffic decay >30% over the past 6 months on a query that still has search volume.
- Articles cited by AI assistants on stale information (run prompt audits — see `references/geo.md` § Measurement).
- Articles in regulated verticals where the underlying rule, threshold, or program parameter has changed (any tax, rate, eligibility number, or regulatory citation).
- Articles that link to dead sources (broken outbound links erode trust signals; check at least quarterly).
- Pillar pages and topic hubs — these earn refresh attention annually regardless of decay because they anchor topical authority for the whole cluster.

**Medium priority:**

- Articles still ranking in the top 3 but on a query whose intent has shifted (e.g., the SERP added an AI Overview, the top results now include a comparison table where yours doesn't).
- Articles with thin original content that could be upgraded with first-party data, screenshots, or a credentialed quote without a full rewrite.
- Comparison and roundup pages that haven't been re-tested in 12+ months — affiliate-style content is structurally exposed after March 2026 unless backed by genuine testing.

**Skip (do not refresh):**

- Articles on dead topics or expired products. Redirect or noindex.
- Articles ranking below position 30 with no traffic. Refresh won't move them — either rewrite from scratch with new research or kill the URL.
- Seasonal articles already past their window (refresh in the run-up to the next cycle, not in the trough).
- Articles whose primary value was a now-stale data snapshot. If the snapshot was the point, the article was never evergreen — write a new annual report at a new URL.

## The refresh playbook

Treat every refresh as a research-first task, not an edit-first task. The order matters.

### Step 1 — Re-run the search intent check

Before opening the existing draft, run the target query in web_search. Note:
- Is there an AI Overview now? What does it cite?
- What's in positions 1–10 today versus when the article was last updated?
- Has the dominant content type shifted (e.g., the SERP moved from informational to comparison)?
- What People Also Ask questions are new?

If the intent has materially changed, the refresh becomes closer to a rewrite. Plan accordingly.

### Step 2 — Verify every statistic against today's primary source

This is the highest-leverage move in any refresh. LLMs hallucinate numbers; refreshes inherit stale numbers from the prior draft. Mandatory:

1. Open every cited URL and confirm the number is still current.
2. For every statistic, capture the *current* number, the source name, the date, and the URL.
3. Replace the inline citation with the new number + date.
4. For statistics that can no longer be located, delete them — don't approximate.
5. Update the "as of" date on every inline-stamped figure.

The same rule from `SKILL.md` § 2.4 applies — but at refresh, stale numbers are more dangerous than during the original draft, because the article has accumulated backlinks and citations betting on accuracy.

### Step 3 — Identify the new information gain

The original article had information gain over the SERP it entered. A refresh needs new information gain over the SERP it's re-entering. The bar is:

- A statistic that wasn't in the prior version, with a 2026 date.
- A section addressing a question the original didn't.
- A scenario, screenshot, or worked example that reflects the current state (current pricing, current UI, current rule).
- A named-expert quote (a new one, or an updated one). LLMs cite quotes; quotes that name the source and date are the single highest-leverage GEO refresh asset.

If the refresh can't produce one of these, the article doesn't need refreshing — leave it alone or kill it. A clean lift over the prior version is the *minimum* threshold; without it, the refresh is a lipstick refresh and risks a downward move.

### Step 4 — Restructure for current SERP and AI Overview eligibility

Compare the article's structure against today's top-ranking competitors and today's AI Overview pattern (if one appears). Specifically:

- **Lead with a 40–60 word direct answer** (above any H2). If the original buried the answer, surface it. AI Overviews extract from the first 60–100 words; opening with a definition or direct answer is the most reliable citation move.
- **Add 40–60 word answers under each H2** that maps to a PAA question. AI assistants pull H2-anchored answers verbatim.
- **Add or refresh a comparison table** where the topic admits one. Tables are reformatted as authoritative summaries by every major LLM (see `references/geo.md` § What gets cited).
- **Add a named-expert quote** with full attribution: "According to [Name], [credential], 'specific quoted claim.'" — this exact structure is the highest-leverage citation magnet.

### Step 5 — Prune ruthlessly

Most refresh failures are additive — writers pile new sections on top of stale ones, ballooning length without lifting quality. Cut, too:

- Sections about features/programs/products that no longer exist.
- Statistics whose source is now dead and that can't be relocated.
- Padding intros, "in conclusion" wraps, and "ever-evolving landscape" framing (see `references/style-guide.md`).
- Bullet lists where every item is the same length and starts with the same part of speech — the structural fingerprint of the original AI-assisted draft, if the article was originally drafted that way.

The post-refresh article should be *tighter* than the pre-refresh article in most cases. Length padding is itself a scaled-content-abuse signal under Google's March 2026 enforcement posture.

### Step 6 — Re-link and re-anchor

When sections move or get cut, internal links break. Required:

- Re-check every internal link in the article. Update anchors to match the new section names.
- Re-check every internal link *to* this article from elsewhere on the site. Update anchors where the topic emphasis has shifted.
- Add new internal links to articles that have been published since the original. A refresh is the natural moment to re-knit the cluster (see the internal-linking section of `references/seo-article.md`).
- Run the outbound-link check: every external citation should resolve to a 200 status. Replace dead Tier-1 sources with their archived versions only when no live equivalent exists.

### Step 7 — Update the visible metadata honestly

The metadata is what Google and AI assistants read to weight freshness. Required:

- Change `dateModified` (both in the visible "Last updated" string and in the Article JSON-LD) only when the page content substantively changed: updated figures, a corrected claim, a new or rewritten section. Never change `datePublished`.
- Add or refresh a visible "Last reviewed" date if the article was reviewed by a credentialed expert as part of the refresh. A re-verification that changed nothing updates "Last reviewed", not `dateModified`.
- Update the byline if the reviewer changed.
- Add a brief, single-sentence "What changed" note near the top for major refreshes ("Updated [Month YYYY] with current [program/rate/rule] numbers and a new section on [topic]."). This is a trust signal — readers, AI systems, and Google's quality raters all read it as accountability.

Do *not* change `dateModified` if Steps 1–6 produced no real change; update "Last reviewed" instead. A bumped date on unchanged prose is the lipstick refresh that gets penalized.

## Update-in-place vs. republish at a new URL

Default to update-in-place. The accumulated backlinks, citation graph, and ranking history are the article's most valuable assets — keep them attached to the existing URL.

**Republish at a new URL only when:**

- The topic has fundamentally shifted. "Best [tool] for 2025" → "Best [tool] for 2026" can be the same URL if the underlying scope is the same. "How to file taxes manually" → "How to file taxes with [new program]" is a different article.
- The original URL contained a year or dated parameter that's now misleading (`/blog/seo-trends-2024/` is a worse home for 2026 content than a year-agnostic slug). Even here, prefer redirecting old → new rather than letting two articles compete.
- The original article was so flawed (wrong byline, scaled-content era, deindexed) that the URL itself is poisoned. Rare.

**When you do move URLs:**

- 301 redirect old → new. Never break links to the original.
- Update internal links across the site to point at the new URL.
- Update sitemap.xml with the new URL and a current `lastmod`.
- Expect a 30–90 day re-equilibration window before rankings stabilize.

## Refresh cadence

| Content type | Refresh cadence |
|---|---|
| Time-sensitive (rates, prices, regulations, program parameters) | Every change to the underlying parameter, no later than 30 days from the change. |
| News-adjacent, fast-moving verticals (AI, crypto, SEO, tax law) | Quarterly minimum; monthly for the top 10 pages by traffic. |
| Evergreen explainers | Annual minimum. Bias toward Q1 refresh so the year-stamp covers the full calendar. |
| Original-data reports | Annual republish at a new URL (`/research/2026-[topic]`) preserving the prior year as a permanent archive. |
| Pillar pages and topic hubs | Annual refresh, plus a mid-year link audit. |
| Comparison and roundup pages | Annual minimum; immediate refresh when a compared product/feature ships a material change. |
| Personal essays and one-off commentary | Generally don't refresh. Let them age. |

## GEO-specific refresh moves

Refreshing for AI-assistant citation is a slightly different operation than refreshing for Google rank. The overlap is significant but not complete (see `references/geo.md`). Add these moves explicitly when GEO is a stated goal:

- **Re-stamp every statistic with the current date** ("As of [Month YYYY], …"). Dated specifics are the strongest citation signal.
- **Replace at least one statistic with a fresher equivalent** even if the old one was still technically valid. LLMs weight freshness heavily on retrieval.
- **Add a comparison table** if the topic admits one and didn't have one. Tables are extracted and reformatted by every major LLM as authoritative summaries.
- **Add a named-expert quote** with credential + date. ChatGPT and Perplexity disproportionately cite content with named-source attributions.
- **Verify the Article JSON-LD `dateModified` matches the last substantive change** — AI assistants read structured data more aggressively than the visible "Last updated" string.
- **Run prompt audits before and after** to measure citation lift (20–50 representative queries through ChatGPT, Perplexity, AI Overviews — see `references/geo.md` § Measurement).

## What not to do

- **Don't refresh just to bump the date.** Without real content delta, the refresh underperforms and risks getting flagged as deceptive freshness.
- **Don't refresh by appending "2026 Update" sections at the bottom.** Integrate updates into the article's logical flow; tacking on a postscript is a structural tell of low-effort refresh.
- **Don't change the URL slug to add a year** ("/seo-guide-2026"). Year-stamped slugs lock you into republishing annually and fragment ranking history.
- **Don't rewrite voice tone in the refresh** unless the original was actively bad. Voice drift across refreshes erodes brand consistency and reads as multi-author churn.
- **Don't refresh more often than the cadence demands.** Constant editing on a stable article is a scaled-editing pattern that some quality raters flag. Stability is itself a trust signal.

## Production checklist

Before delivering a refreshed article, every item must be checked.

**Triage**
- [ ] Triage tier confirmed (high / medium / skip). If skip, delivered as a "do not refresh, here's why" note.
- [ ] Search-intent re-check completed for the target query.
- [ ] Information-gain delta identified (one of: new statistic, new section, new scenario, new quote).

**Research**
- [ ] Every statistic re-verified against today's primary source with a working URL.
- [ ] Every outbound link returns 200; dead links replaced or removed.
- [ ] Inline "as of [Month YYYY]" dates updated.

**Drafting**
- [ ] 40–60 word direct answer present in the lead.
- [ ] At least one new piece of original content (statistic, table row, scenario, quote, screenshot) added.
- [ ] Sections about defunct features/programs/products pruned.
- [ ] Length neutral or shorter than pre-refresh (unless the topic genuinely demands new sections).
- [ ] Style audit re-run on touched sections (see `references/style-guide.md` § Self-check).

**Linking**
- [ ] Internal links within the article re-checked and anchors updated.
- [ ] Internal links *to* this article from elsewhere on the site re-checked.
- [ ] New internal links added to articles published since the original.

**Metadata**
- [ ] `dateModified` changed in visible text AND in Article JSON-LD only if content substantively changed; otherwise only "Last reviewed" updated. `datePublished` untouched.
- [ ] "Last reviewed" date added or refreshed if a credentialed reviewer touched the piece.
- [ ] Single-sentence "What changed in [Month YYYY]" note added near the top (for major refreshes).
- [ ] Byline or reviewer credit updated if the reviewer changed.

**GEO (when AI-citation lift is a goal)**
- [ ] At least one stat replaced with a fresher equivalent.
- [ ] Comparison table present if the topic admits one.
- [ ] At least one named-expert quote with credential + date.
- [ ] Pre-refresh prompt audit captured (baseline citations).
- [ ] Post-refresh prompt audit scheduled 30 days out.

## Verdict

Refresh is the highest-ROI on-site investment for any site with ranked content. The discipline is small but unforgiving: real content delta, verified statistics, honest dates, and tight pruning. Lazy refreshes underperform new drafts. Done well, a refresh recovers decayed rankings *and* lifts AI citations on a page you've already paid to research.
