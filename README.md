# Pubcraft ✍️

> **The Claude skill that operates like a senior content strategist — and replaces $400+/month of SaaS in the process.**

Pubcraft turns Claude into a senior writer + SEO strategist with current 2026 knowledge of every major publishing surface: Google's E-E-A-T rules, LinkedIn's 360Brew algorithm, X's open-source Grok ranking, Reddit's culture-by-subreddit, YouTube's stair-step hooks, podcasting's cold-open teaser, Ghost's ActivityPub layer, Perplexity's citation patterns, Hacker News mod logic, the EU AI Act, and 16 other surfaces.

It does the research, cites every number, enforces a banned-words list, and explains *why* it flags each issue (Sept 2025 Quality Rater Guidelines, March 2026 core update, AI-detection classifiers, platform norms). Output is production-grade Markdown: comparison tables, ✅/❌ audits, prioritized fix lists, schema code blocks. It tells you when a draft isn't publication-ready and what a compliance officer still needs to review.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Claude Code](https://img.shields.io/badge/Claude_Code-skill-orange)](https://www.anthropic.com/claude-code)
[![Version](https://img.shields.io/badge/version-0.9.0-blue)](./CHANGELOG.md)
[![skills.sh](https://img.shields.io/badge/skills.sh-listed-000000)](https://www.skills.sh/thevrus/pubcraft/pubcraft)

[![⬇ Download pubcraft.skill (one-click chat install)](https://img.shields.io/badge/⬇_Download-pubcraft.skill-0066FF?style=for-the-badge)](https://github.com/thevrus/pubcraft/releases/latest/download/pubcraft.skill)

---

## Why this exists

Default LLM output is statistically the most-penalized content on the internet right now.

Google's [March 2026 core update](./skills/pubcraft/SOURCES.md#1-google--search-quality-ranking-and-updates) sharpened SpamBrain enforcement; AI content farms lost 60–90% of organic visibility. Page #1 organic CTR drops by [34.5% when an AI Overview appears](./skills/pubcraft/SOURCES.md#2-ai-search--geo--aeo--llmo) (Semrush, 10M-keyword study). Medium suspends accounts for AI-only earning. LinkedIn deboosts generic GPT prose with its [360Brew classifier](./skills/pubcraft/SOURCES.md#4-platform-algorithms--primary--official-sources). Reddit downvotes the moment "It's important to note that…" hits the page.

Yet most "AI writing" tools optimize for the wrong thing: producing text that *looks* finished. That's the trap.

Pubcraft optimizes for content that **survives the platform**, **reads as authentically human**, **gets cited by AI search**, and **doesn't get the user sued in regulated verticals**. The output is sometimes shorter than you expected, opinionated, and structurally different from the blog post you typed in.

That's intentional. That's what works in 2026.

---

## What pubcraft does that "AI writers" don't

Each rule below traces to a primary source. Full bibliography in **[SOURCES.md](./skills/pubcraft/SOURCES.md)**.

**🔬 Mandatory web research before drafting.**
Runs `web_search` and `web_fetch` against the live SERP, the actual People-Also-Ask, and primary sources (BLS, Federal Reserve, regulatory filings, peer-reviewed research). Every number in the output has a working URL. Statistics that can't be verified get deleted, not approximated.
*Why:* Sept 2025 [Quality Rater Guidelines](./skills/pubcraft/SOURCES.md#1-google--search-quality-ranking-and-updates) flag "rephrased existing content with no original information" as Lowest Quality.

**🎯 Platform-native, not "social copy."**
A LinkedIn post and a Reddit post share zero structural conventions. Pubcraft loads only the rules for the surface you asked for: 1,300–1,900 chars on LinkedIn, 240–270 chars on X, 200–800 words on Reddit (most subs), 21–34 seconds on TikTok, 80-char title on Hacker News, full five-piece launch package on Product Hunt.
*Why:* Each ratio comes from the platform's own ranking signal: [X open-source weights](https://github.com/xai-org/x-algorithm) (reply ≈ 27× like), LinkedIn 360Brew, [OpusClip 118k-video study](./skills/pubcraft/SOURCES.md#5-industry-studies-and-benchmarks) for short-video.

**🚫 An anti-slop style guide that actually bites.**
40+ hard-banned words (*delve, tapestry, pivotal, leverage, robust, multifaceted, navigate, unlock,* …). Banned structure: "It's not just X — it's Y." Em-dashes capped at one per 500 words. Mandatory two falsifiable specifics (names, dates, numbers) per 500 words. Self-audit runs before delivery.
*Why:* [Originality.ai, GPTZero, Copyleaks](./skills/pubcraft/SOURCES.md#3-ai-detection-and-style-fingerprinting) flag perplexity + burstiness; "Not X, but Y" appears in ~3% of LLM output vs. <0.1% of human-edited prose.

**⚖️ YMYL and regulated-vertical compliance, surfaced automatically.**
Ask for a mortgage article and pubcraft surfaces TILA, Reg Z, RESPA, ECOA, Fair Housing, SAFE Act/NMLS, inserts `[COMPLIANCE TBD]` placeholders for vertical disclaimers, and tells you a human compliance officer needs to review before publishing. Same for medical (FDA/FTC), legal (state bar), investment (SEC/FINRA), insurance (state DOI), cannabis, gambling.
*Why:* Google QRG treats YMYL trust as the dominant E-E-A-T pillar; named credentialed authors gained 15–25% in the [March 2026 core update](./skills/pubcraft/SOURCES.md#1-google--search-quality-ranking-and-updates).

**🤖 Built for AI search citation, not just clicks.**
Dedicated GEO (Generative Engine Optimization) reference covers what gets cited by ChatGPT, Gemini, Perplexity, Claude, and Google AI Overviews, with dated share tables that name their tracker. ChatGPT referrals convert at ~14.2% versus ~2.8% from organic. Being cited matters more per visit than ranking. Includes why third-party mentions matter more for AI citation than own-domain work.
*Why:* [Princeton GEO study](./skills/pubcraft/SOURCES.md#2-ai-search--geo--aeo--llmo) (statistics-with-context cited 3–4× more), Sedestral 2026 conversion data, Ahrefs/BrightEdge brand-mention analyses.

**📜 2026-current AI disclosure rules.**
TikTok C2PA. YouTube synthetic-content toggle. Meta auto-labeling. EU AI Act Article 50 (effective Aug 2, 2026, fines up to €15M or 3% global turnover). California SB 942 / AI Transparency Act (operative Aug 2, 2026 after AB 853, covered providers). The JUMBF-stripping reality on LinkedIn / X / Bluesky / Threads cross-posts and the hybrid embed + visible-label + sidecar pattern that survives it. Pubcraft knows which apply per surface and per audience.
*Why:* [EU AI Act Article 50, California SB 942, C2PA Content Bindings spec](./skills/pubcraft/SOURCES.md#6-compliance-and-disclosure), YouTube mandatory disclosure (May 21, 2025), TikTok C2PA auto-labeling (1.3B+ videos since Jan 2025).

**📦 Progressive-disclosure architecture.**
The skill is split across 25 reference files and loaded on demand. An article task loads the pipeline, the style guide and the SEO reference; a social post loads the style guide and one platform file. Faster, cheaper, more focused.
*Why:* Anthropic's [Agent Skills design pattern](https://docs.anthropic.com/en/docs/agents-and-tools/agent-skills/skills-quickstart). Load only what the task needs.

---

## See it in action

A real LinkedIn post, generic-AI vs pubcraft:

### ❌ Generic AI

> Excited to share some thoughts on the evolving landscape of B2B marketing in 2026. In today's fast-paced world, it's more crucial than ever to leverage data-driven insights and craft compelling narratives that resonate with your target audience.
>
> Through my work with several pivotal clients, I've come to believe that authentic engagement is the cornerstone of sustainable growth. By harnessing the power of personalization and embracing a multifaceted approach, brands can navigate the complexities of today's marketplace and unlock unprecedented opportunities.
>
> What are your thoughts? Drop a comment below! 👇

LinkedIn's 360Brew classifier deboosts this on sight. Tier-1 banned words (leverage, harness, navigate, unlock, multifaceted, pivotal, evolving). Tricolons. Zero specifics. Engagement bait.

### ✅ Pubcraft

> A founder DM'd me Tuesday with the same problem I've now seen 11 times this quarter:
>
> They're spending $14K/month on paid LinkedIn, getting solid CTR (1.8%), and closing zero deals.
>
> Their dashboard says the campaign works. Their bank account says it doesn't.
>
> Here's what's actually happening in 2026, and why it's getting worse:
>
> LinkedIn's targeting got materially better in late 2024. The 360Brew model knows who your ICP is. The clicks you're paying for are real ICP humans.
>
> The problem isn't reach. It's that those same humans are seeing 40+ B2B ads a week and the bar for "this is worth a 30-min call" has moved.
>
> What's working for the three clients I have at >$80K MRR right now:
>
> – Cutting paid spend by 60–70%.
> – Reallocating to one well-researched comparison post per week.
> – Pinning that post for two weeks while reps share it 1:1 with named prospects.
>
> One client went from 4 demos/month at $11K spend to 23 demos/month at $3K spend over Q1. Same ICP. Different shape.
>
> Curious if anyone running paid LI right now is seeing the inverse: paid still pulling weight without an organic substance layer underneath. If so, what's working?

Specific scenario in the first 210 chars (the "see more" cutoff). Real numbers. Takes a position. Genuine question, not engagement bait. Zero Tier-1 banned words. Em-dash count: 0.

#### Side by side

| Signal | Generic AI | Pubcraft |
|---|---:|---:|
| Tier-1 banned words | 7 | 0 |
| Concrete numbers | 0 | 12+ |
| Specific scenario in first 210 chars | No | Yes |
| Takes a position | No | Yes |
| CTA shape | Engagement bait | Genuine question |

Same brief. Different planet.

**Worked examples for X, Reddit, and Product Hunt:** [`skills/pubcraft/examples/`](./skills/pubcraft/examples/)

---

## Coverage

| Surface | What pubcraft knows |
|---|---|
| **SEO articles** | 2024–2026 spam policies, Sept 2025 Quality Rater Guidelines, E-E-A-T, schema (Article in, HowTo out, FAQPage schema optional/no rich result since May 2026, FAQ-content-from-PAA still required, Dataset for first-party data), Core Web Vitals 2026 targets, on-page metadata (title 50–60 chars, meta 120–158 chars, H1↔title alignment), length-scaled internal linking, URL/IA placement (`/research/`, `/[hub]/`, `/blog/`), original-data report format with methodology + Limits |
| **GEO / AEO / LLMO** | Citation-magnet patterns for ChatGPT, Perplexity, AI Overviews, Claude, Gemini; technical floor (server rendering, schema, robots.txt for AI crawlers); brand-mention strategy |
| **LinkedIn** | 360Brew algorithm, dwell-time priority, link penalties, document carousels, named-scenario teardowns |
| **X (Twitter)** | Open-source Grok ranking weights (reply ≈ 27× like, conversation ≈ 150× like), Premium boost economics, long-form vs. thread tradeoffs, Grok sentiment layer |
| **Reddit** | Subreddit decision tree, specificity test for titles, comment-led marketing, branded-subreddit play, ban-bait moves |
| **Product Hunt** | Curated featuring criteria, full five-piece launch package (tagline, description, gallery, first comment, response templates) |
| **Newsletters (Substack / Beehiiv / Ghost)** | Distribution mechanics across all three; Notes/Boosts/ActivityPub; post-MPP open-rate honesty; Ghost 6.0's social web layer; when each platform wins |
| **Medium** | Boost as the only meaningful distribution lever, AI-only-earning ban policy, what's surviving in 2026 |
| **Hacker News** | Front-page score formula, second-chance pool, Show/Ask/Launch HN conventions, comment craft |
| **YouTube long-form** | Five-system algorithm (Browse, Suggested, Search, Subs, Shorts), satisfaction signals, A/B testing reality, MrBeast stair-step + Veritasium open-loop + tutorial three-act structures, thumbnail/title craft, mandatory AI disclosure (May 21, 2025), inauthentic-content rule (July 15, 2025), RPM by category |
| **Podcasts** | Solo and interview architecture, mandatory cold-open teaser, full-essay show notes for SEO, Apple auto-transcripts, the 2026 video-podcast reality (YouTube #1), monetization beyond CPM, NotebookLM disclosure norms |
| **Short-video (TikTok / Reels / Shorts)** | Length sweet spots, 3-second hook templates, Hook→Problem→Solution→CTA architecture, mandatory C2PA AI disclosure |
| **Threads / Bluesky / Mastodon** | Now-tab discovery, custom feeds, Starter Packs, Mastodon cultural rules (alt-text, CWs, CamelCase hashtags) |
| **Quora** | State of the platform in 2026, where it still pays off, where it doesn't |
| **Indie Hackers** | The canonical "I built X in N months and it makes $Y" milestone format |
| **Dev.to / Hashnode** | Canonical-URL strategy, code-block ratios, why hallucinated APIs are unforgivable |
| **Compliance** | Financial, investment, medical, legal, insurance, cannabis/gambling/alcohol, plus EU AI Act Article 50 (Aug 2, 2026) and California SB 942 / AI Transparency Act (operative Aug 2, 2026); JUMBF-stripping caveat for cross-platform repost (LinkedIn / X / Bluesky / Threads) with the hybrid embed + visible-label + sidecar pattern; escalation callouts for urgent-variant resources across health/financial/legal/investment |

---

## Install

Pubcraft is a standard Claude Agent Skill. It works in every surface that supports custom skills.

**Fastest path (any agent, via [skills.sh](https://www.skills.sh/thevrus/pubcraft/pubcraft)):**

```bash
npx skills add thevrus/pubcraft
```

The [`skills` CLI](https://github.com/vercel-labs/skills) drops `pubcraft` into the right directory for whatever agent it detects (Claude Code, Cursor, and others). No clone, no manual copy.

### Claude Code (CLI / IDE extensions)

**Plugin marketplace (recommended):**

```bash
/plugin marketplace add thevrus/pubcraft
/plugin install pubcraft@pubcraft
```

**Direct copy:**

```bash
git clone https://github.com/thevrus/pubcraft.git
cp -r pubcraft/skills/pubcraft ~/.claude/skills/   # personal (all projects)
cp -r pubcraft/skills/pubcraft .claude/skills/     # project-only
```

The VSCode and JetBrains Claude Code extensions read from the same `~/.claude/skills/` directory, so a single install covers all of them.

**Skill managers** like [Chops](https://chops.md/) auto-discover skills dropped into `~/.claude/skills/`.

### Claude.ai (web) and Claude desktop apps

Custom skills are available on **Pro, Max, Team, and Enterprise** plans (not the free tier). The Mac and Windows desktop apps share the web client's skill registry, so a single upload covers both.

**One-click install (recommended):**

[![⬇ Download pubcraft.skill](https://img.shields.io/badge/⬇_Download-pubcraft.skill-0066FF?style=for-the-badge)](https://github.com/thevrus/pubcraft/releases/latest/download/pubcraft.skill)

1. Click the button above to download `pubcraft.skill` (the latest release artifact, auto-built from each tag).
2. In Claude, open **Customize** → **Skills** → **Upload skill** (also reachable as **Settings → Capabilities → Skills**; Anthropic renames this panel occasionally — if you don't see it, check the `/` command menu for `Skills`).
3. Select the `pubcraft.skill` file and toggle the skill on.
4. Type `/pubcraft` or just describe what you want to publish. The skill activates automatically when you ask Claude for any public-facing content.

> **Heads up:** Claude expects an uploaded skill to be a ZIP that contains a *folder* with `SKILL.md` inside (not `SKILL.md` at the root). The released `.skill` is shaped correctly. If you build your own ZIP from a clone, zip the `skills/pubcraft/` folder, not its contents.

**Manual install** (if your network blocks GitHub releases or you want to modify the skill first):

1. Clone the repo and run `npm run build` to produce `dist/pubcraft.zip`.
2. Or download the source as a ZIP, then re-zip `skills/pubcraft/` on its own.
3. Upload that ZIP via the same **Upload skill** dialog.

**Org-managed install (Team/Enterprise admins):** upload `pubcraft.skill` via the workspace-level skills panel and the skill becomes available to every member without per-user setup.

### API / Anthropic SDK (Claude Agent SDK)

If you are building your own agent on the [Claude Agent SDK](https://docs.anthropic.com/en/docs/agents-and-tools/agent-skills/skills-quickstart), point the SDK's skill loader at `skills/pubcraft/`. Pubcraft is a plain skill folder (`SKILL.md` plus `references/` and `examples/`), so any compliant runtime picks it up.

### Verify it works

Ask: *"Write a 200-word LinkedIn post about a marketing experiment that flopped."* If loaded, Claude asks a clarifying question (audience, vertical) and refuses to write "Excited to share…" A generic response means the skill isn't loaded; check the install path.

---

## Use

Ask Claude like any writer. Pubcraft activates automatically and routes to the right platform rules.

```
Write a 1,500-word guide on negotiating medical bills, targeting "negotiate medical bill".
```

```
Draft a Reddit post for r/Entrepreneur about a $40K marketing experiment that failed.
```

```
Write a 30-second TikTok script: "I tested 5 SEO tools — here's the one that actually moved rankings."
```

```
Optimize this article for AI search — I want to be cited in Perplexity and AI Overviews.
```

---

## Architecture

```
skills/pubcraft/
├── SKILL.md                    # universal context (~255 lines, always loaded)
├── SOURCES.md                  # bibliography for every claim — used to cite mechanisms
├── references/                 # 25 platform/topic files, loaded on demand
│   ├── article-pipeline.md     # order of work for any article: brief, voice, research, draft, citation check, edit, review
│   ├── style-guide.md          # anti-AI-slop rules + "Why these rules exist" (loaded for all drafting)
│   ├── output-formatting.md    # report templates for audits, reviews and briefs (not loaded for articles)
│   ├── seo-article.md          # article structure + production checklist
│   ├── geo.md                  # AI-search citation strategy
│   ├── citability-scoring.md   # 0–100 paragraph-level citability audit rubric
│   ├── competitor-compare.md   # head-to-head "how do I outrank X" methodology
│   ├── compliance.md           # regulated-vertical handling
│   ├── youtube-long-form.md    # full upload package (script, thumbnail, title, description)
│   ├── podcast.md              # solo + interview, show notes, monetization
│   ├── newsletters.md          # Substack / Beehiiv / Ghost
│   └── …                       # one file per remaining platform
└── examples/                   # worked ❌/✅ samples per major platform
    ├── linkedin-example.md
    ├── x-example.md
    ├── reddit-example.md
    └── product-hunt-example.md
```

An article task loads `SKILL.md + article-pipeline.md + style-guide.md + seo-article.md`. A social task loads `SKILL.md + style-guide.md + one platform reference`. `SOURCES.md` loads only when Claude cites a specific source.

---

## What pubcraft does NOT do

- **Generate "publication-ready" content for regulated verticals.** Legal, financial, and medical drafts always end with `[COMPLIANCE TBD]` placeholders and an explicit recommendation to route through a human compliance officer.
- **Write internal docs, README files, or code comments.** Different rules apply.
- **Post for you.** Pubcraft drafts. You ship.
- **Promise rankings or featuring.** No skill can. Algorithms move; human judgment intervenes; the work compounds over months.
- **Run launch operations** (hunter outreach, waitlist mobilization, scheduling). That's a separate problem.

---

## Still on you

- Human compliance review for regulated verticals.
- Quarterly reverification. Platform algorithms shift: LinkedIn changes quarterly, X's open-source algorithm refreshes monthly, Google ships 2–4 core updates a year.
- A real credentialed reviewer byline on YMYL articles.
- The first 60 minutes of engagement on Reddit, X, and LinkedIn after publishing. Pubcraft writes the post; you have to be online.

---

## Contributing

Issues and PRs welcome. Voice is intentionally opinionated; generic-ifying PRs will be declined.

If you spot algorithm or platform changes that contradict what's in the skill, open an issue with a primary source. The whole point is that the rules are current.

## License

MIT. See [LICENSE](./LICENSE).

---

**Version:** 0.9.0 · **Last research pass:** December 2026 (compliance, GEO, Google updates, style; other platform files carry their own dates) · **Author:** thevrus
