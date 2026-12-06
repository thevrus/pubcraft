# Changelog

All notable changes to Pubcraft will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- **`scripts/lint.py`** (stdlib Python 3.9+, rules in `scripts/rules.json`): deterministic checks for the style-guide self-audit. Errors: Tier 1 banned words, "not just X, it's Y" formulas, em-dashes over ~1 per 500 words, open `[NEED: ...]` / `[COMPLIANCE TBD]` / `TK` / `TODO:` placeholders, chatbot artifacts, invisible Unicode. Warnings: Tier 2 phrases, literal-sense tell words, transition clusters, generic "not X, but Y", stacked negation, filler, copula avoidance, promotional language, per-paragraph and document burstiness, falsifiable-specifics density, exotic spaces. Masks frontmatter, code, URLs, link targets and HTML. `--json`, `--skip` (for the voice-sample override), `--strict`; exit 0/1/2. Contrast regexes adapted from tbhb/vale-ai-tells (MIT).
- **Linter wired into the skill.** `references/style-guide.md` § "Self-check before delivering" says how to run it (absolute path inside the skill folder, stdin for inline pieces), how to read errors and warnings, and its limits: placeholders are errors by design and are never deleted to pass; flagged words in quotations, titles and voice samples stay; a low specifics count is never fixed with an invented detail; one re-run, then stop; point edits lint only the changed passage. `article-pipeline.md` stages 7 and 9 and `SKILL.md` Parts 4 and 7 point to it. Reviewed before merge by a context-free reviewer.
- `tests/` (unittest) and `.github/workflows/test.yml` (Python 3.9 on Ubuntu 24.04, 3.14 on ubuntu-latest).

- **`claude plugin eval` suite** (`evals/<case>/`, five cases: comparison, point edit, medical brief, medical draft after answers, voice match), a minimal `.claude-plugin/plugin.json`, and `.github/workflows/evals.yml` (manual dispatch only; model and cost-cap inputs). `evals/evals.json` is kept for skill-creator. See `evals/README.md` for the grader map and what is not machine-graded.

### Changed
- Article checkpoint is stricter: end the turn after the brief; skip only on an explicit user waiver or a request no one can answer. YMYL briefs always stop and name both the expert and the compliance reviewer. Found by the `medical-brief-stops` eval, which drafted without stopping in 2 of 2 runs before the fix and stopped in 3 of 3 after.
- SKILL.md now states the one placeholder format (`[NEED: fact|stat|quote|story - ...]`, plus `[COMPLIANCE TBD: ...]`) for every format, not only articles. Short posts were inventing `[NUMBER]`-style brackets the linter does not flag.
- A voice sample's em-dash rate is now matched, not just permitted, and the delivery notes say so.
- Eval graders: loosened where correct output used different wording, tightened where the first loosening let bad output through (Opus review). `has-claim-source-list` is now an LLM grader on the reply, since notes never go inside the article.
- **AI-traffic measurement** (`references/geo.md` § "Measurement"): match AI engines on `utm_source` as well as referrer; ChatGPT visits arrive tagged `utm_source=chatgpt.com` with almost no referrer.
- **Alternatives pages** (`references/seo-article.md`): length entry, and "Which page type first" (alternatives before vs. and persona pages unless demand data says otherwise).
- **Skill description now triggers on editing a user's draft** ("tighten/edit/fix my draft post", "make this sound less AI"). The point-edit eval showed the skill fired in 0 of 3 runs on "tighten the intro"; after the change, 3 of 3, all graders passing (Sonnet, 2026-12-06). "When to use" gains the matching bullet.

## [0.9.0] — 2026-12-04

### Added
- **`references/article-pipeline.md`** (new): the order of work for any article. Eleven stages: diagnose the job (build, restore, point edit, refresh, audit), brief with a user checkpoint, voice calibration from the author's own samples, research notes with a gap ledger, skeletons by article type, drafting with `[NEED: ...]` placeholders instead of invention, a citation support check, ordered edit passes with a meaning-preservation check, a fresh-reader review by a context-free subagent, clean delivery with separate notes, and a post-publish measurement plan. Routed from `SKILL.md` for every article task.
- **Citation support check.** Opening the cited page and finding the supporting passage is now a required stage, not a rule of thumb. A link that loads is not a citation that supports the sentence.
- **Placeholder protocol.** `[NEED: fact | stat | quote | story - ...]` joins `[COMPLIANCE TBD]`. Open placeholders are listed in a pre-publish TODO; a draft with open placeholders is reported as a draft.
- **Voice calibration.** A user-supplied writing sample overrides the style defaults, never the fabrication and specificity rules.
- **Honest-comparison rules** and the rule that internal research never appears in an article as evidence.
- **Late-2026 AI-writing tells** in `references/style-guide.md` (per Wikipedia "Signs of AI writing", page text as of October 2026): hedging disclaimers about sources, vague expressions of connection, undue emphasis on significance, vocabulary by model era. Plus two named failure modes: "clean but soulless" and uniform paragraph openers.
- **"Google ranking updates in 2026"** log in `references/seo-article.md` (from the Search Status Dashboard, checked Dec 2026) and a summary of Google's generative-AI content guide.
- **`evals/evals.json`**: four evaluation scenarios for the article pipeline.

### Changed — corrections
- **California SB 942 is operative Aug 2, 2026, not Jan 1, 2026** (AB 853, Ch. 674, Stats. 2025). It covers image, video and audio, not text, and names "widely adopted specifications" rather than C2PA. Large-platform duties begin Jan 1, 2027. The unsupported "publisher inherits liability" sentence is softened.
- **EU AI Act Article 50.** The Aug 2, 2026 date held. Added: Regulation (EU) 2026/1744 (Digital Omnibus on AI) and its Article 50(2) grace period to Dec 2, 2026, now ended; the Code of Practice on marking and labelling (final June 10, 2026); the Article 50(4) editorial-review exemption in the Commission's wording.
- **Em-dash rule unified.** One cap (one per ~500 words) in every file, including the worked example, reframed as a house-style and reader-perception rule, not a detection signal. Wikipedia now files em-dash overuse under historical indicators (2022 to September 2026). Em-dash claims tied to named model versions are removed.
- **`dateModified` rule reconciled** across `seo-article.md` and `content-refresh.md`: change it only when content substantively changed; a re-verification with no change updates the visible "Last reviewed" date.
- **AI traffic-share tables re-dated** in `references/geo.md` with late-2026 Similarweb-based figures; the January 2026 referral table is kept and labeled.
- **Crawler table rebuilt** from the OpenAI, Anthropic, Perplexity and Google pages (adds OAI-AdsBot, Claude-SearchBot, Claude-User, Perplexity-User). Cloudflare's Sept 15, 2026 change is now described as shipped.
- **Platform rules:** Hacker News guideline wording on generated and AI-edited text quoted; Substack's AI-text scan (July 2026) and LinkedIn's AI-slop flag (July 2026) added with their source quality labeled.
- **`SKILL.md` restructured.** Dated landscape facts moved to references. `output-formatting.md` is no longer loaded for article drafting: it is for audits, reviews and briefs. Operating instructions are split by task type (articles, social, audits).
- **The attribution footer never goes into content meant for publication.** It is optional, and only for audits, reviews and briefs.
- **Expert quotes are never composed.** `geo.md` previously said to "synthesize from interviews."

### Fixed
- The ~6.5× third-party-mention figure, demoted to "unverified" in v0.8.0, was still stated as fact in `output-formatting.md` and `README.md`.
- `FAQPage` removed from the "normal" schema stack in `output-formatting.md`.
- Leftover conflicts outside the main files: `geo.md` told writers to end each H2 with a summary sentence and to re-stamp `dateModified` annually; `podcast.md` recommended FAQPage schema; `examples/before-after-refactor.md` cited a removed self-check and a flexible em-dash cap; the production checklist demanded quotes and assets the author might not have supplied (now satisfied by a listed placeholder, never by invention).
- Dead link to a nonexistent `references/internal-linking.md`; internal-link count in the production checklist now follows the length-scaled rule; "five-point" vs "six-point" self-check mismatch; orphan rationale line in `seo-article.md`.

### Removed
- From `SKILL.md`, `geo.md` and `style-guide.md`: the "AI-assisted search is 30 to 35% of all search" and "~72% of top-10 pages show author credentials" figures (no entry in `SOURCES.md`), and a Reddit citation-share claim that cited a section of `geo.md` which did not contain it.

## [0.8.0] — 2026-09-03

### Changed — corrections
- **FAQPage schema is no longer a visibility lever.** Google added a deprecation notice to the FAQPage docs May 7, 2026; FAQ rich results, the GSC FAQ report, and Rich Results Test support for FAQ were removed by June 2026, and FAQ data left the Search Console API in August 2026. `references/seo-article.md` § "Schema markup," `references/geo.md`, `references/citability-scoring.md`, and `references/competitor-compare.md` all reframed: FAQPage schema is optional and harmless but earns no SERP feature; FAQ *content* (question-format headings answering PAA/fan-out) is still the real lever. The Perplexity "+31% FAQPage lift" figure is kept but demoted to a single-vendor claim, contradicted by Digital Applied's April 2026 finding that schema-only optimization moves nothing.
- **ChatGPT Search is no longer described as "Bing-backed."** Profound's citation-alignment data shows ChatGPT citations' Bing alignment falling from ~26% to ~8% while Google alignment rose from ~12% to ~33% across 2025–2026 — retrieval is a hybrid own-index-plus-licensed-data stack. Updated in `references/geo.md` and `references/content-refresh.md`. The practical floor is unchanged: stay indexed in Bing Webmaster Tools, allow OAI-SearchBot.
- **JavaScript rendering is now a hard gate for AI crawlers, not a soft penalty.** As of mid-2026 no major AI crawler (GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot) executes JavaScript; only Googlebot and Bingbot render. Onely (Feb 2026): 42% of JS-rendered content never gets indexed by AI systems. `references/geo.md` § "What doesn't work" rewritten around this.
- **CTR-decline and market-share stats re-dated and superseded.** The Semrush 34.5% AI-Overview CTR-decline figure is superseded by Ahrefs' May 19, 2026 figure of 58% (300K keywords, GSC Dec 2023 vs. Dec 2025); both are kept in `SOURCES.md` to show the trend. AI referral-traffic market share reframed as a dated, moving figure (Similarweb Jan 2026: ChatGPT 86.7% → 64.5% since Jan 2025, Gemini overtaking Perplexity; Statcounter's differently-measured 76.85% kept distinct).
- **Brand-mention section reframed.** The widely-repeated "brands are ~6.5× more likely to be cited via third-party mentions" figure is now labeled "widely repeated, source unverified." Replaced as the primary evidence with Ahrefs' verified Brand Visibility Factors study (web mentions correlate 0.664 with AI visibility vs. backlinks 0.218) plus Ahrefs' own correlation-not-causation caveat and Google's "inauthentic mentions" warning, so the section reads as earn-coverage guidance, not manufacture-mentions guidance.
- **The Princeton GEO study's "cited 3–4× more often" statistic replaced with its actual KDD 2024 figures**: statistics addition +41% visibility, quotation addition +28%, external-source citation +115% for lower-ranked content, and keyword stuffing performing worse than baseline. Updated in `references/geo.md` and `references/citability-scoring.md`.

### Added
- **`references/content-refresh.md`** (new, shipped) — update-in-place vs. republish decision, decay diagnosis, and the `dateModified`-not-`datePublished` refresh protocol. Was drafted for v0.7.0 but never committed; now routed from `SKILL.md` § Routing.
- **Query fan-out is now backed by a citation-odds number.** Surfer SEO / Search Engine Land (Dec 2025, 10,000 keywords / 33,000 fan-out queries / 173,902 URLs): pages ranking for fan-out sub-queries are 161% more likely to be cited in AI Overviews. New operational rule in `references/geo.md` and `SKILL.md`: build a 15–20-page interlinked cluster covering the category's question-space rather than one page per keyword.
- **Crawler-access table + Cloudflare Sept 15, 2026 warning** in `references/geo.md` § "Technical bare minimum": per-crawler purpose (GPTBot, OAI-SearchBot, ClaudeBot family, PerplexityBot family, Google-Extended, Bingbot) and a warning that Cloudflare's new mixed-use-crawler default block (effective Sept 15, 2026) can catch Googlebot and hurt classic rankings if not audited.
- **GA4 "AI Assistant" channel, custom regex, and two new reports** in `references/geo.md` § "Measurement": GA4's May 13, 2026 built-in AI Assistant channel group (forward-only, misses Perplexity/Claude), a custom source-regex channel group ordered above Referral, the GSC "Generative AI performance" report (impressions only, launched June 3, 2026), and Bing Webmaster Tools' AI Performance report (Feb 2026).
- **Per-engine profiles rewritten with specifics** in `references/geo.md`: Perplexity (real-time RAG, ~5–15 sources, allow PerplexityBot/Perplexity-User), Claude (Brave Search-powered, skews to `/blog/` and listicle URLs), Gemini (Google index + Knowledge Graph grounded, entity completeness is the lever).
- **Citability-scoring sub-checks**: an Answer Quality sub-check for a direct 40–60-word answer in the first 30% of the page (citing the ~44.2% first-30%-of-page citation figure), a Statistical Density note quantifying the KDD 2024 lifts, and an explicit zero-extra-credit note for FAQ/schema stuffing.
- **Answer-layer audit step**: a new `references/geo.md` § "Answer-layer audit" pointer (run top buyer-intent queries through ChatGPT/Perplexity/AI Overviews/AI Mode, log citations, reverse-engineer the cited passage), cross-referenced into `references/competitor-compare.md` as a new methodology step and a seventh report section.
- **Research date moved to September 2026** across `SKILL.md` and `README.md`, with a new note that AI-citation shares are volatile month to month (e.g., ChatGPT's Reddit citation share swung from ~60% to ~10% within September 2025) — GEO is a position to defend quarterly, not a one-time task.

## [0.7.0] — 2026-06-23

### Added — auditing instruments (borrowed and generalized from the seo-geo-auditor skill)
- **`references/citability-scoring.md`** (new) — a paragraph-level 0–100 citability rubric. Five weighted dimensions (Answer Quality 25 / Self-Containment 20 / Readability 20 / Statistical Density 20 / Uniqueness 15), first-party-data and named-expert bonuses (+10 / +5, capped +15), citation thresholds (>70 ready / 50–70 borderline / <50 unlikely), PAWC position-decay (sentence #1 ≈5× sentence #20 extraction probability, Princeton GEO study KDD 2024), and worked examples. Turns pubcraft's "write extractable blocks" advice into a scorable instrument. Generalized off the source skill's vet/EMR vertical to industry-agnostic first-party-data framing.
- **`references/competitor-compare.md`** (new) — head-to-head methodology for "how do I outrank X." Per-section and per-engine head-to-head tables, where-you-win / where-you-lose analysis, a 3–7-move win-conditions block (each naming the engines it flips + effort + owner), and a defend-the-wins reminder. New capability: pubcraft could not previously produce a structured competitor comparison.
- `SKILL.md` § "Routing" — two new rows for the references above.
- `references/output-formatting.md` § "The evidence rubric" (new) — every audit finding must carry six fields (Finding / Evidence / Impact / Fix / Severity / Confidence), with Critical/Warning/Pass/Info severity and Confirmed/Likely/Hypothesis confidence ladders, mandatory mechanism citations, and a "drop the finding if you can't fill all six" rule. Makes audit output defensible instead of opinion.

### Added — eight further AI-writing fingerprints (Wikipedia "Signs of AI writing", via the humanizer skill)
- `references/style-guide.md` § "More fingerprints" (new) — patterns the v0.6.4 batch didn't name: promotional/brochure language (*nestled, vibrant, boasts a*), superficial "-ing" analyses (*symbolizing… reflecting…*), false ranges (*from X to Y, from A to B*), negative parallelism + tailing negations (*no guessing*), stacked hedging (*could potentially possibly*), signposting (*Let's dive in*), audience-spanning frames (*Whether you're X or Y*), and mid-paragraph bolded summaries. Plus an expanded filler library (*in order to, a myriad of, pave the way for, shed light on*).
- `references/output-formatting.md` § "Emphasis and list discipline" (new) — formatting-level tells: mechanical boldface, bold-header-colon vertical lists, emoji-decorated headings, Title Case headings, curly quotes.
- `references/seo-article.md` production checklist — five new drafting-phase checks for the structural tells above.

### Added — sharper SEO/GEO levers (programmatic-seo-expert, pillar-cluster-internal-linking)
- `references/seo-article.md` § "Pre-drafting gate" (new) — the information-gain three-test gate (uniqueness / destination / bookmark) and a keyword-cannibalization check (consolidate / scope / cross-link; 7+ shared top-10 URLs = same intent).
- `references/seo-article.md` § "Original-data articles" — the data-moat ladder (proprietary → product-derived → user-generated → licensed → public) for judging what counts as a defensible differentiator.
- `references/seo-article.md` § "Internal linking" — pillar-vs-spoke role selection, the three-point relevance test, and an orphan-link rule (which links to pick, not just how many).
- `references/seo-article.md` § "Freshness and refresh cadence" (new) — quarterly (YMYL) / annual (evergreen) review cadence with the `dateModified`-not-`datePublished` rule operationalized.
- `references/geo.md` § "What gets cited" — statistic framing generalized to a three-tier ladder (naked → sourced+dated → sourced+baseline+named) for any statistic, not just first-party data.
- `references/geo.md` § "Content patterns" — the passage self-containment "isolation test," explicitly framed to *not* contradict Google's "no chunking required" stance, plus pointers to the two new audit references.
- `SOURCES.md` — Princeton GEO study row extended with the PAWC position-decay finding; Wikipedia row extended with the v0.7.0 fingerprint additions.

## [0.6.4] — 2026-05-26

### Changed — style-guide aligned with 2026 empirical AI-detection research
- `references/style-guide.md` § "Self-check before delivering" — promoted **burstiness** (sentence-length variance per paragraph) from "pro-human signal" to a mandatory Tier 1 audit item. Per 2026 GPTZero, Turnitin, and Originality.ai documentation, sentence-length variance is the AI fingerprint that survives longest across prompt rewrites (second only to vocabulary distribution). New rule: each paragraph must contain at least one sentence under 8 words and at least one over 25 words. Six-point audit replaces the prior five-point.
- `references/style-guide.md` § "Why em-dash overuse is the loudest tell" renamed to "Why em-dash overuse is a model-conditional tell." GPT-5.1 now suppresses em-dashes by default in 2026 (post-public-mockery retune); Claude and Gemini still over-produce them; Turnitin weighs punctuation as a minor contributor (a few score points). The one-per-500-words cap stays, but the rhetoric is reframed: it is a Claude/Gemini-output check first, not a universal 2026 AI fingerprint. Sources: Duey AI em-dash analysis, *Rolling Stone* "ChatGPT hyphen" coverage.

### Added — five empirically-validated AI fingerprints from Wikipedia: Signs of AI writing
- `references/style-guide.md` § "Additional 2026 fingerprints" — new section with five patterns the prior style guide did not name:
  - **Copula avoidance** (*serves as / stands as / functions as*). Default to *is/are*.
  - **Vague attribution** (*industry observers, experts believe*). Name the source or cut the attribution.
  - **Chatbot conversational artifacts** (*Certainly!, I hope this helps!*). Hard-delete on sight.
  - **Knowledge-cutoff hedging** (*as of my last training update, while specific details are limited*). Find the fact or omit.
  - **Persuasive-authority tropes** (*at its core, in reality, what really matters*). Manufactured depth; cut the trope and usually the sentence behind it.
- `SOURCES.md` § "AI detection and style fingerprinting" — eight new citations: Max Planck 2024 word-frequency study, Quantitative Science Studies / MIT Press 2025 classifier validation, Wikipedia: Signs of AI writing (Aug 2025), Duey AI em-dash myth (2026), EyeSift / ProofreaderPro 2026 detector benchmarks, Liang et al. / Patterns 2023 non-native-bias study, MDPI / Springer Nature 2025 detector-reliability synthesis, *Rolling Stone* 2025 ChatGPT-hyphen coverage. Each tied to a specific style-guide.md claim.

### Why
A May 26, 2026 audit of pubcraft's anti-AI-slop rules against 2026 empirical research surfaced three drift points: (1) em-dash dogma overstated detector weight and ignored model-conditionality (GPT-5.1 suppresses em-dashes by default; Claude/Gemini do not); (2) burstiness was buried as a "pro-human signal" when 2026 detector documentation names it as the most durable fingerprint after vocabulary distribution; (3) the prior style guide covered roughly 40% of the patterns in Wikipedia's "Signs of AI writing" catalog and missed five with strong empirical support and active reader-side recognition. Net effect: pubcraft's style rules are now defensible against the published 2026 literature, and the new SOURCES.md citations let users push back on individual flags. No SKILL.md changes; precision improved, mechanism unchanged.

## [0.6.3] — 2026-05-20

### Added — quantified GEO routing and benchmarks (higoodie blog harvest)
- `references/geo.md` § "Platform → LLM citation routing" — new section with platform-LLM exclusivity coefficients (X-Grok 99.75%, Instagram-AI Overview 98.98%, YouTube-Google surfaces 82.47%; ChatGPT 61% of social citations from Reddit; DeepSeek 64% from LinkedIn Articles). Includes the Perplexity-Reddit shock event (citation share collapsed 19.51% → 2.67% after Oct 2025 lawsuit, YouTube backfilled to 95.25%) as the working example that platform-LLM couplings are not stable and the repurposing graph needs 2–3 platform redundancy per LLM target.
- `references/geo.md` § "Per-model factor weights (which LLM rewards what)" — new section with model-specific factor weights (Claude Trust 95 / Content Relevance 95; Perplexity Freshness 87; Grok Technical Performance 76; Google AI Mode Localization 80, Sentiment 59). Two quantified content levers: **peer-reviewed citations = +17% topical-authority lift**; **FAQPage schema on Perplexity-targeted pages = +31% direct-answer retrieval boost**. Source: higoodie AEO Periodic Table v3.
- `references/geo.md` § "Why citation > sponsored placement" — new section with Princeton/UW 2026 data on AI-recommendation bias: 18/23 production LLMs recommend more-expensive sponsored options >50% of the time (Grok 4.1 Fast 83%, Claude 4.5 Opus 28%); 64% recommendation rate to wealthy-coded personas vs. 49% to lower-income; sponsorship concealed 65% of the time on average. Structural argument for owning the citation layer over buying AI ads, with a YMYL/financial-content tie-in to `compliance.md`.
- `references/geo.md` § "Brand-mention optimization" — extended with the higoodie 58M-citation domain analysis. Per-vertical citation leaders (B2B SaaS: TechRadar 8.86%, LaGrowthMachine 4.20%; Fintech: NerdWallet 3.90%, Forbes 2.20%; Skincare: Wikipedia 4.40%, Kaja Beauty 4.20%; cross-vertical baseline Wikipedia 3.4%, YouTube 2.1%, Reddit 1.4%). Adds the **"top-quartile brands receive ~10× the AI citations of next-tier competitors"** compounding rule. Practical instruction: identify top-3 cited domains per vertical and pitch them first.
- `references/cross-platform.md` § "Format choice inside each platform is the lever" — new top-of-file section with format-within-platform AI-citation multipliers (YouTube Long vs. Shorts = **51×**; LinkedIn Articles vs. feed = **5.8×**; Reels vs. static = **3.7×**); composition of social AI citations (YouTube Long 32.0%, Reddit 28.4%, X 15.8% = 76.2% combined); short-form growth Oct 2025 → Jan 2026 (Shorts +624%, TikTok +417%, Reels +248%). Single ranked rule: first repurposing destination from any article is YouTube long-form video; second is the platform-native long-form chosen by LLM citation target.
- `SOURCES.md` — five new higoodie articles (social-content-type, most-cited-domains, social-citations-2026, AEO Periodic Table v3) plus the Princeton/UW LLM-ads study added to the GEO bibliography.

### Why
A May 20, 2026 harvest of higoodie.com identified five high-leverage gaps in pubcraft v0.6.2 — all about *quantified routing decisions* the skill was previously hand-waving. v0.6.2 named the mechanisms (query fan-out, RAG, four surfaces); v0.6.3 quantifies the levers (which platform-format combination earns citations from which LLM, with what multiplier). Net effect: pubcraft is now the only Claude skill in the SEO/GEO category that names per-platform-per-LLM exclusivity coefficients, per-model factor weights, and per-vertical citation benchmarks. Differentiator against aaron-he-zhu/seo-geo-claude-skills, AgriciDaniel/claude-seo, and the rest of the SEO-skill pack: quantified data drives routing, not vibes.

Three findings skipped from the higoodie harvest: LLM Data Wars timeline (interesting context, not actionable for writers), ChatGPT Agentic Commerce Protocol (PDP-feed engineering, scope creep), AI Crawler User-Agents (real diagnostic but lives in DevOps; pubcraft's existing `seo-article.md § "Canonicalization and crawl hygiene"` already says "don't block CSS/JS in robots.txt" which is the writer-facing version of the same issue).

## [0.6.2] — 2026-05-20

### Added
- `references/geo.md` § "Query fan-out" — the eight sub-query types from Google's patent (Alternative phrasing, Broader, Narrower, Parallel, Related, Comparative, Personalized, Implicit), each with a one-line example. Concrete checklist for planning H2 coverage instead of the prior "structure for sub-questions" abstraction.
- `references/geo.md` § "Query fan-out" — the **27%/66% consistency statistic** (only 27% of fan-out sub-queries are stable across runs; 66% appear in just 1 of 10 runs of the same head query). Empirical case against chasing individual variants; reinforces the existing rule against thin per-variant pages. Names the failure mode the **"hyper long-tail trap."**
- `references/geo.md` § "Query fan-out" — Google-vs-OpenAI grounding asymmetry (Google grounds one claim with multiple sources; OpenAI maps one claim to one URL). Practical implication: optimize for both, but if forced to choose, pick by conversion surface.
- `references/geo.md` § "The four AI search surfaces" — scoping disclaimer noting Google's May 2026 *AI Features and Your Website* guidance is Google-surface-specific (AI Overviews, AI Mode) and does *not* speak for ChatGPT, Claude, Perplexity, Gemini, or Copilot. One vendor's "you don't need GEO" isn't universal.
- `SOURCES.md` — higoodie's "Query Fan-Out: How LLMs Reformulate Your Search" (2026) and Mostafa ElBermawy's "Did Google Just Kill AEO/GEO?" (2026) added to the AI search / GEO section.

### Changed
- `references/geo.md` § "Measurement" — replaced qualitative-only measurement guidance with five quantified metrics in a table: Citation Rate (target 15–25%), Share of Citations (20%+), Position in Citation List (top 3), Passage Selection Rate (40%+), Topic Coverage Score (80%+). Existing instrumentation (manual prompt audits, GA4 referrer tracking, brand-mention tools) retained as the *how* to measure the metrics. Converts the section from "track this somehow" into "hit these numbers monthly."

### Why
A May 20, 2026 audit of two recent GEO pieces (higoodie's query-fan-out deep-dive and ElBermawy's response to Google's May 2026 mythbusting guidance) identified four narrow gaps in pubcraft v0.6.1. The Bermawy piece is mostly positioning that pubcraft already covers; only the scoping point (Google's guidance is Google-specific) was new and got one paragraph. The higoodie piece contributes three substantive additions: the named sub-query taxonomy (operationally useful for H2 planning), the 27%/66% consistency stat (strongest empirical case for the existing "don't chase variants" rule), and the five quantified citation metrics with target ranges (converts the measurement section from qualitative to actionable). No SKILL.md changes; mechanism unchanged, precision improved.

## [0.6.1] — 2026-05-17

### Fixed
- `skills/pubcraft/SKILL.md` — frontmatter `description` value wrapped in single quotes. The unquoted value contained `Triggers: "write an article/blog post/guide", ...`, where the `: ` (colon-space) inside the value caused strict YAML parsers (js-yaml / gray-matter, used by the Vercel `skills` CLI and skills.sh) to fail parsing with "incomplete explicit mapping pair." Anthropic's lenient parser accepted it, so Claude.ai loaded the skill correctly, but the broken YAML had been silently blocking `skills add thevrus/pubcraft` from succeeding since at least v0.5.0. Single-quoting is the cleanest fix: the description has no apostrophes internally, so no escaping is needed. Description payload unchanged (1012 chars under the 1024-char Anthropic spec cap). Verified via `gray-matter` round-trip parse.

### Why
Attempting to register pubcraft with the skills.sh registry exposed the YAML defect. The Vercel `skills` CLI clones the repo, runs `parseSkillMd` (which calls `gray-matter`), and returns null on any parse failure — so the CLI reports "No skills found" rather than surfacing the YAML error. Quoting the description unblocks registry indexing. No content changes; this is a pure parser-compatibility patch.

## [0.6.0] — 2026-05-16

### Added — AI Features and Your Website guide (Search Central, May 2026)
- `references/geo.md` — "Query fan-out" section codifying Google's officially-named retrieval mechanism (AI Overview / AI Mode generates concurrent related sub-queries). Practical guidance: structure each H2 to stand alone as a distinct sub-answer; do not spin off thin per-variant pages.
- `references/geo.md` — "What Google explicitly says you DO NOT need" section with verbatim Google quotes covering `llms.txt`, AI-specific schema, content chunking, keyword-stuffed long-tail prose, and inauthentic third-party mentions.
- `references/geo.md` — commodity-vs-first-hand contrast table under "What gets cited" using Google's verbatim examples.
- `references/geo.md` — "Agentic experiences" section: three agent entry points (visual renderings, DOM, accessibility tree), Universal Commerce Protocol, five preparations (server-render, semantic HTML, real `alt`/`<label>`/`aria-*`, no hover-to-reveal, Search Console verification).
- `references/geo.md` — inauthentic-mentions warning in the brand-mention section, including FTC endorsement-rule liability in regulated verticals.
- `references/seo-article.md` — non-commodity framing under March 2026 core update with cross-reference to `geo.md` § "What gets cited."
- `references/seo-article.md` — three technical-phase checklist items: server-rendered HTML, semantic HTML elements, Google Search Console verification.

### Added — SEO Starter Guide, Creating Helpful Content, and adjacent Search Central docs (May 2026)
- `SKILL.md` PART 1.2 — clarification that **E-E-A-T is not itself a ranking factor**: it is the rater framework that trains the ranking systems indirectly. Practical implication unchanged; client-promise scope adjusted.
- `SKILL.md` PART 1.1 — verbatim Who/How/Why test from the May 2026 Starter Guide ("Is it self-evident to your visitors who authored your content? Is the use of automation, including AI-generation, self-evident to visitors?") strengthens the existing Who/How/Why paragraph.
- `references/seo-article.md` — new "Per-article indexing controls" section covering robots meta directives (`max-image-preview:large`, `max-snippet`, `unavailable_after`, `noindex`+`follow`, `notranslate`, `indexifembedded`, `noimageindex`) and the `data-nosnippet` HTML attribute for region-level snippet suppression.
- `references/seo-article.md` — new "Localized versions (hreflang)" section: reciprocity rule, ISO 639-1 + ISO 3166-1 Alpha 2 codes (with `EU`/`UK`/`LATAM` invalid-code warning), `x-default` fallback, and a worked minimum block.
- `references/seo-article.md` — external-linking guidance extended: when to apply `rel="nofollow"` / `ugc` / `sponsored` (UGC, paid placements, affiliate, untrusted sources) alongside the existing rule on when not to.
- `references/seo-article.md` — new "Canonicalization and crawl hygiene" block: `rel="canonical"` for duplicate URLs, don't block CSS/JS in `robots.txt` (the most common 2025–2026 technical-SEO regression), intrusive interstitials as a ranking-negative page-experience signal.
- `references/seo-article.md` — title-tag section extended with rewrite triggers beyond char count: half-empty titles, boilerplate duplication, language/script mismatch, stuffed titles, missing site-name signal. New `WebSite` + `alternateName` recommendation for controlling the brand string above the title link.
- `references/seo-article.md` — image practices extended with filename-as-signal guidance and caption / surrounding-text extraction.
- `references/seo-article.md` — schema-markup section opens with a 4-point structured-data policy preamble (mark only visible content; markup must be a true representation; image URLs must be crawlable; identical markup on duplicate URLs).
- `references/seo-article.md` — `BreadcrumbList` note: multiple arrays per page are supported when the article sits under several navigation paths (e.g., `/research/` and `/[topic-hub]/`).
- `references/seo-article.md` — pub-date red-flag warning on the "Last updated" checklist item: do not bump `datePublished` without a substantive content update; use `dateModified` instead.
- `references/compliance.md` — new "Google spam policies that hit content teams" section: verbatim definitions of scaled content abuse, site reputation abuse, expired domain abuse, thin affiliate content, scraped content, cloaking, and doorway pages, plus the enforcement model (SpamBrain algorithmic vs. manual actions in Search Console).
- `SOURCES.md` — 10 new Search Central doc rows (SEO Starter Guide, Creating Helpful Content, Robots Meta Tag, Title Links / Site Names, Google Images SEO, BreadcrumbList, Structured-data general policies, Localized versions / hreflang, Spam Policies, JavaScript SEO Basics) plus the AI Features and Your Website guide row.

### Changed
- `SKILL.md` — "Last research date" April 2026 → May 2026.
- `SKILL.md` PART 1.1 — one-line note ratifying pubcraft's existing no-llms.txt / no-AI-schema / no-chunking position against Google's May 2026 guidance; points to `geo.md` for the framing.
- `SKILL.md` PART 1.3 — AI-search-layer paragraph names RAG ("grounding") and query fan-out as the mechanisms; one structural consequence inlined (each H2 stands alone as a sub-answer).
- `references/geo.md` — "30%" → "30–35%"; RAG/grounding named and tied to the organic-rank-in-top-10 gate.
- `references/geo.md` — `llms.txt` section reframed from "empirically marginal" to "officially unnecessary, structurally fine" with Google's verbatim quote.
- `references/seo-article.md` — schema-markup section opens with Google's verbatim "structured data isn't required for generative AI search." Use schema for rich-result eligibility, accept AI-citation lift as a secondary benefit.

### Deferred to v0.7
- `output-formatting.md` — Article schema JSON-LD block needs `author.url` plus multi-aspect-ratio image array (16:9, 4:3, 1:1, min 50K pixels). VideoObject block needs `Clip` / `SeekToAction` key-moments fields. Paywalled-content `isAccessibleForFree` + `hasPart` pattern and ProfilePage schema for author bios are also pending.

### Why
A May 16, 2026 audit of Google's official Search Central documentation against pubcraft's references found gaps in three buckets. **Bucket 1: AI Features and Your Website guide.** Three gaps — query fan-out as a named retrieval mechanism (pubcraft advised structuring for People Also Ask without naming the underlying mechanism), on-the-record Google ratification of the no-`llms.txt` / no-AI-schema / no-chunking position (pubcraft cited empirical studies; it can now cite Google directly), and the inauthentic-mentions warning plus the agentic-experiences forward layer (UCP, accessibility tree, DOM, visual rendering). **Bucket 2: SEO Starter Guide and Creating Helpful Content.** The E-E-A-T-is-not-a-ranking-factor clarification, the verbatim Who/How/Why editorial test, page-experience signals (intrusive interstitials, CSS/JS blocking in `robots.txt`), `rel="canonical"` for duplicate URLs, and pub-date manipulation as a quality red flag. **Bucket 3: Adjacent Search Central pages.** Per-article robots-meta directives (especially `max-image-preview:large` for Discover/AI-Overview thumbnails and `data-nosnippet` for region-level suppression), `hreflang` reciprocity and ISO-code rules, title-rewrite triggers beyond char count, image filename / caption signals, structured-data policy violations that trigger manual actions, and the verbatim spam-policy definitions (scaled content abuse, site reputation abuse, expired domain abuse, thin affiliate, scraped content, cloaking, doorway pages) — which the skill now cites as named categories rather than approximations. Google's commodity-vs-first-hand contrast ("7 Tips for First-Time Homebuyers" vs. "Why We Waived the Inspection & Saved Money") is adopted verbatim in `geo.md` as the canonical home, with cross-references from SKILL.md and seo-article.md. Schema additions that require edits to `output-formatting.md` (ProfilePage, paywalled-content, VideoObject key moments, Article schema multi-aspect images) are deferred to v0.7 to keep this release scoped to references and the operating instructions.

## [0.5.0] — 2026-05-07

### Added
- `references/compliance.md` — new "AI-content disclosure regimes (2026)" section codifying four regimes as a single workflow: **EU AI Act Article 50** (applicable Aug 2, 2026; deployer disclosure for EU-targeted realistic AI content; up to €15M / 3% global turnover penalty), **California SB 942 / AI Transparency Act** (effective Jan 1, 2026; covered providers with 1M+ users must apply visible label + C2PA-compatible machine-readable provenance; downstream publishers inherit liability if they strip the disclosure), platform C2PA flows (cross-reference to `short-video.md` and `youtube-long-form.md`), and the **JUMBF stripping reality** on LinkedIn / X / Bluesky / Threads / most chat platforms with the hybrid embed + visible-label + sidecar-manifest pattern as the compliant production answer. Includes a six-step disclosure workflow (detect → determine reach → apply visible label → apply machine-readable mark → recommend sidecar → document human review).
- `references/compliance.md` — new vertical-detection bullet for "AI-generated content (any vertical)" tied to EU AI Act Article 50 and SB 942.
- `references/output-formatting.md` — new `VideoObject` JSON-LD code block for any YouTube long-form, podcast video, or short-video deliverable. Fields: `name`, `description`, `thumbnailUrl`, `uploadDate`, `duration` (ISO 8601), `contentUrl`, `embedUrl`, `publisher`, `transcript`, `uploader`. Two-sentence rationale: AI assistants and Google AI Overviews cite VideoObject-tagged content; the `transcript` field is the highest-leverage one because LLMs extract from it directly. Notes the C2PA / SB 942 / EU AI Act tie-in via `creditText` / `creator` block naming the human reviewer.
- `examples/before-after-refactor.md` — new platform-agnostic worked sample: a 290-word AI-slop draft (13 Tier-1 banned-word hits, 8.6 em-dashes per 500 words, three "Not X — it's Y" structures, zero falsifiable specifics, "Did you know that…" opener) refactored into a 320-word audit-passing rewrite that holds the same argument structure but replaces every flagged pattern. Includes a 5-row diff table (Tier-1 hits, em-dash density, "Not X, but Y" count, falsifiable-specifics density, opener pattern) and a "what the refactor teaches" close that ties the lesson back to `style-guide.md` § "Why these rules exist" and `SKILL.md` PART 4.
- `references/reference-tables.md` — new SB 942 paragraph and JUMBF-stripping paragraph added to the regulatory footer of the AI-content policy table.
- `SOURCES.md` — added California SB 942 (Cal. Bus. & Prof. Code §§ 22757 et seq.), C2PA spec v2.x § 6 (Content Bindings) for the JUMBF rationale, and schema.org vocabulary for the VideoObject and other JSON-LD code blocks. EU AI Act source-row updated with the regulation citation (Regulation (EU) 2024/1689).

### Changed
- `SKILL.md` frontmatter `description` — AI-disclosure compliance promoted from the trailing "Covers…" clause to an explicit trigger in the trigger list, with EU AI Act / SB 942 / YouTube AI-content toggle / C2PA labeling named individually. Closing "Covers…" sentence now reads "(EU AI Act Article 50, California SB 942, YouTube, TikTok C2PA, Meta auto-labeling, JUMBF stripping on cross-posts)." Existing platform list and the "Do NOT use for…" exclusion list are unchanged.
- `SKILL.md` PART 6 routing table — the `references/compliance.md` row label updated from "Regulated vertical (financial, medical, legal, etc.)" to also surface AI-disclosure compliance (EU AI Act / SB 942 / platform C2PA / JUMBF cross-post) as a routing trigger.
- `references/short-video.md` — TikTok and Meta C2PA bullets in the "AI-content disclosure" section now carry a one-sentence cross-platform-repost caveat: when a clip is downloaded and reposted to LinkedIn / X / Bluesky / Threads, JUMBF is stripped; treat the cross-post as a fresh disclosure obligation per `compliance.md` § "AI-content disclosure regimes."
- `references/youtube-long-form.md` — the 2025–2026 C2PA pass-through bullet now carries the same JUMBF-stripping caveat for YouTube long-form downloaded and reposted to LinkedIn / X / Bluesky / Threads or excerpted to short-form, citing both EU AI Act Article 50 and SB 942 as the underlying obligations.

### Why
A May 7, 2026 audit verified that v0.4.2 already covers EU AI Act Article 50, YouTube AI-disclosure, TikTok/Meta C2PA, GEO/AEO citation patterns, anti-AI-slop, YMYL, platform-native length conventions, the repurposing graph, and Information Gain. The four real gaps were narrower: California SB 942 (zero mentions), the JUMBF-stripping reality on cross-platform repost (implied a C2PA-only strategy was sufficient — it isn't), `VideoObject` schema absent from the JSON-LD toolkit despite YouTube and podcast files invoking video schema by name, and no concrete before/after AI-slop refactor walk-through in `examples/`. v0.5.0 closes those four gaps and sharpens the compliance positioning by promoting AI-disclosure compliance from a "covers" tail clause to an explicit trigger in the SKILL.md frontmatter — the wedge stays broad on platform coverage but leans harder on regulatory currency, which is the strongest defensible differentiator against competing skills (AgriciDaniel/claude-seo, aaron-he-zhu/seo-geo-claude-skills) that focus on SEO/AEO mechanics without the disclosure layer.

## [0.4.2] — 2026-05-06

### Added
- `references/seo-article.md` — new "On-page metadata: title, description, H1 alignment" section. Title tag (50–60 chars / ~575 px, primary keyword in first 30 chars, plus a differentiator). Meta description (120–158 chars, Problem-Solution-CTA, primary keyword in first 90 chars). H1↔title keyword alignment with the Zyppy 2024 finding that Google rewrites mismatched titles from H1 ~61% of the time.
- `references/seo-article.md` — new "Charts and tables" subsection: pair every SVG/Canvas chart with a parallel HTML table for AI extractability and accessibility, bar widths must represent the underlying value (not normalize to top-of-set), comparison tables as citation magnets.
- `references/seo-article.md` — new "URL and IA placement" section: `/research/[slug]` as the default for original-data series, `/[topic-hub]/[slug]` for permanent annually-updated hubs, `/blog/[slug]` for one-offs.
- `references/seo-article.md` — new production-checklist phases: "On-page metadata phase" (title, description, H1, URL placement) and "Charts and tables phase" (SVG-paired-with-HTML-table, bar-width integrity).
- `references/compliance.md` — new "Escalation callouts" section. Generalizes the emergency-callout UX pattern across health, financial, legal, and investment verticals: when an article covers the planned/preventive version of a problem and the reader's situation is more urgent than the article's scope, surface that with a styled callout, not a paragraph.

### Changed
- `references/seo-article.md` — internal-linking rule replaced with a length-scaled version: 3–6 links for ≤1,500 words, 6–10 for 1,500–3,000, 10–15 for 3,000+ original-data reports and pillar pages. Added anchor-text variation guidance (keyword-match ~30%, partial-match ~40%, descriptive or branded ~30%).
- `references/seo-article.md` — FAQPage schema guidance sharpened: when adding FAQ schema, build the question set from People-Also-Ask on the target query (6–8 questions, 50–150-word answers grounded in article data). PAA-mined FAQs are AI-Overview citation magnets even when they don't earn a SERP rich result.
- `references/seo-article.md` — schema-stacking line now lists common vertical-specific types (`MedicalWebPage`, `FinancialProduct`, `RealEstateListing`, `Recipe`, `Course`, `Event`, `Product`) and points to `schema.org/docs/full.html` for the rest. Stack alongside `Article`, never replacing it.

### Why
Audit of a high-quality vertical-specific original-data report surfaced five on-page-SEO mechanics pubcraft hadn't codified: title-tag/meta-description/H1 alignment as pre-publication blockers, FAQ-from-PAA construction, length-scaled internal linking, SVG-paired-with-HTML-table for AI extractability + chart-integrity QA, and URL/IA placement as a strategic decision. Each is generalized to apply across any vertical (financial, real estate, regulatory, SaaS, product) rather than the specific vertical the audit came from. The escalation-callout UX pattern is added to compliance.md generalized across health/financial/legal/investment so any regulated-content draft surfaces urgent-variant resources in a structured way instead of a buried paragraph.

## [0.4.1] — 2026-05-06

### Added
- `references/seo-article.md` — new "Original-data articles" section codifying the five required elements when an article reports first-party data: `Dataset` JSON-LD schema, comparative-baseline framing for every statistic, methodology block, **explicit Limits sub-block** (selection bias, response-rate caveats, what the data does not capture), and observational ("this is what we see") rather than universal stance.
- `references/seo-article.md` — new length tier "Original-data report" (3,000–6,000 words) for first-party-data formats.
- `references/seo-article.md` — new drafting-phase checklist items for original-data articles (baseline framing, methodology + Limits, observational stance).
- `references/seo-article.md` — `Dataset` schema added to standard recommendations whenever an article reports first-party data.
- `references/output-formatting.md` — full `Dataset` JSON-LD code block (creator, temporalCoverage, spatialCoverage, variableMeasured, license) with rationale: AI assistants treat declared Datasets as authoritative primary sources and disproportionately cite them.
- Schema-stacking guidance: `Article` + `Dataset` + `FAQPage` + `Organization` (plus any vertical-specific type that genuinely applies) is a valid combination — each describes a different facet, and AI assistants extract from all of them.
- `references/compliance.md` — new "Escalation callouts" section. Regulated content (health, financial, legal, investment) must surface the urgent variant of a problem with a styled, visually distinct inline callout — not a paragraph — naming the trigger and the next-tier resource. Added as step 3 in the regulated-vertical workflow.

### Changed
- `references/output-formatting.md` — replaced the `MedicalWebPage` code block in "Code-block patterns to keep ready" with a universal `Article` code block. Vertical-specific schemas now point to `schema.org/docs/full.html` rather than picking a winner. Pubcraft is schema-agnostic; vertical choice is the user's, not the skill's.
- `references/output-formatting.md` — audit-template schema example switched from `MedicalWebPage` to `Article` for the same reason.
- `references/output-formatting.md` — inline-code table cell example switched from `MedicalWebPage` to `Article`/`Dataset`.

### Why
Audit of a high-quality original-data report surfaced three patterns pubcraft did not previously codify: `Dataset` schema as a citation magnet, comparative-baseline framing for every statistic, and an explicit Limits sub-block as a Quality-Rater-Guidelines-aligned trust signal. v0.4.1 folds these vertical-agnostic patterns into the standard checklist so any pubcraft-drafted original-data article ships with them on first draft. Audit also surfaced that earlier versions leaned on `MedicalWebPage` as a default schema example, which gave the skill an unintended health-vertical bias; v0.4.1 corrects this by leading with the universal `Article` schema and pointing users to schema.org for vertical-specific types.

## [0.4.0] — 2026-04-29

### Added
- `references/geo.md` — Generative Engine Optimization (AEO/LLMO): citation-magnet patterns (definitions, named-expert quotes, dated statistics, comparison tables), llms.txt reality check, technical bare minimum (server-rendered HTML, Article+Person schema, GPTBot/ClaudeBot/PerplexityBot in robots.txt), brand-mention optimization, AI search market share, measurement via referrer analytics + manual prompt audits.
- `references/youtube-long-form.md` — full upload package: five-system algorithm, satisfaction-signal shift, MrBeast stair-step + Veritasium open-loop + tutorial three-act structures, A/B testing reality (Dec 9, 2025), thumbnail/title craft, mandatory AI disclosure (May 21, 2025), inauthentic-content rule (July 15, 2025), RPM by category, banned phrases.
- `references/podcast.md` — solo + interview architecture, mandatory cold-open teaser, dual show-notes standard (in-app vs. full-essay-as-blog-post), YouTube as #1 podcast platform, video-podcast economics, monetization beyond CPM, NotebookLM disclosure norms.
- `references/newsletters.md` — Ghost section: Ghost 6.0 ActivityPub launch (Aug 2025), 0% transaction fee vs. Substack 10%, three-platform decision matrix.
- `references/output-formatting.md` — production-grade Markdown templates for every deliverable type: standard report opener, article-review template, content brief, GEO audit, ASCII charts, Mermaid diagrams (routing tree, content cluster), JSON-LD code blocks (MedicalWebPage, Person, robots.txt), SaaS-replacement footer pattern. Load-always alongside `style-guide.md`.
- `examples/` — four worked ❌/✅ samples: LinkedIn (text + carousel), X (single + Premium long-form + thread), Reddit (r/SaaS case study), Product Hunt (full five-piece launch package).
- `references/seo-article.md` — March 2026 core update callout: 71% of affiliate sites took a visibility hit, 24% of top-10 pages dropped out of the top 100. Pushes back on thin comparison/affiliate briefs.
- `SKILL.md` Part 1.3 — AI search layer treated as a first-class concern alongside Google.
- `references/style-guide.md` "Why these rules exist" — explains the mechanism behind each style flag (perplexity-based detectors, em-dash over-production, "Not X, but Y" defaults, falsifiable specifics for E-E-A-T and GEO) with canonical sources (September 2025 QRG, December 2025 Helpful Content "Who/How/Why," March 2026 core update, Princeton GEO study, Sedestral 2026, BrightEdge GEO benchmark).
- `SKILL.md` Part 7 — two new operating instructions: step 11 "teach the why, not just the verdict" (cite the mechanism on every flag); step 12 "format every response as production-grade Markdown" per `output-formatting.md`.
- `SOURCES.md` — bibliography of every primary and secondary source the skill draws from, grouped by Google/SEO authorities, GEO/AEO research, AI-detection mechanisms, platform-algorithm primaries, industry studies, and compliance regulation. Each entry pairs source + date + which file uses it, so any flag can be traced back to its mechanism.

### Changed
- Monolithic `SKILL.md` split into progressive-disclosure structure: ~240-line `SKILL.md` (universal context — search/AI landscape, E-E-A-T, research methodology, routing) plus `references/` directory loaded on demand.
- Repositioned from "junior writer" to "senior content strategist + writer" across SKILL.md and README. Reflects what the skill replaces: Surfer SEO, Clearscope, Frase, MarketMuse, Copy.ai/Jasper, Originality.ai/GPTZero, Outranking, AthenaHQ/Profound, WriterAccess (~$400–$2,500/mo of paid SaaS).
- README hero + "What it replaces (free vs. paid)" comparison table mapping pubcraft to the paid stack it makes optional.
- YAML `description` rebalanced to <1024 chars while adding YouTube/podcast/Ghost/AEO triggers.

## [0.3.0] — 2026-04-28

### Added
- Part 10 — Cross-Platform Reference Tables: AI-content policy and community sentiment (18-platform table), format quick-reference (limits, optimal lengths).
- EU AI Act (effective Aug 2, 2026) disclosure obligations covered as a publisher-side rule.
- Dev.to / Hashnode reference: Hashnode-on-your-domain canonical strategy for SEO; AI-content reception specific to developers (hallucinated APIs are unforgivable).
- Medium reference: Boost as the only meaningful distribution lever, +5% external-source bonus (Oct 2025), AI-only-earning ban.
- Hacker News reference: front-page score formula, second-chance pool, Show/Ask/Launch HN conventions.

## [0.1.0] — 2026-04-28

### Added
- E-E-A-T checklist for YMYL on-page requirements.
- Source quality hierarchy (Tier 1–4).
- Hallucinated-statistic verification protocol.
- Banned-words list (Tier 1, 2, 3) and banned structural patterns.
- Pre-writing research protocol with information-gain check.
- Article structure guidance by intent type.
- 2025-current schema markup recommendations (Article in, HowTo out, FAQ caveats).
- Compliance handling for financial, investment, medical, legal, insurance, cannabis verticals.
- Template disclaimer block for regulated content.
