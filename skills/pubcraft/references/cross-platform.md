# Cross-platform repurposing

Load this reference when the user wants the same idea across multiple platforms.

## Format choice inside each platform is the lever (the 2026 citation data)

Before deciding which platforms to repurpose into, decide **which format inside each platform** the writing should take. The format choice matters more than the platform choice for AI-citation outcomes. Higoodie's 2026 social-content-type analysis found:

| Platform | Format A → Format B | AI-citation multiplier |
|---|---|---|
| **YouTube** | Shorts → **Long-form video** | **51×** |
| **LinkedIn** | Feed post → **Article (long-form)** | **5.8×** |
| **Instagram** | Static post → **Reels** | **3.7×** |
| **X** | Reply → **Original post** | ~3× |
| **Reddit** | Comment → **Self-post in a real subreddit** | ~2.5× |

Composition of AI-citation traffic (higoodie 2026, all surfaces):
- **YouTube Long Videos: 32.0%** — single largest source of AI citations across all engines.
- **Reddit Posts: 28.4%** — second-largest, dominant on ChatGPT.
- **X Posts: 15.8%** — dominant on Grok (99.75% exclusivity).
- These three formats together account for **76.2%** of all social AI citations.

Short-form is also growing fast, even though it doesn't yet rival long-form. Oct 2025 → Jan 2026 citation growth: **YouTube Shorts +624%, TikTok +417%, Instagram Reels +248%**. Worth investing in if you're starting from zero, but it shouldn't replace the long-form lift.

**The single rule that follows from this data**: if AI citations are a strategic goal, the *first* repurposing destination from any article should be a **YouTube long-form video** (script + on-camera or AI-narrated, 8–15 minutes), and the *second* should be the platform-native long-form (LinkedIn Article, Reddit self-post, or X original post), chosen by which LLM is the priority citation target per `references/geo.md` § "Platform → LLM citation routing". Short-form video and image-only posts come after the long-form pieces are shipped, not before.

## Per-platform structural rewrite rules

If the user has an article or LinkedIn post and wants the same idea across multiple platforms, Pubcraft does **not** copy-paste it. Each platform requires structural rewrite:

- **Article → LinkedIn:** Pull the single most contrarian or specific finding. 1,300–1,900 chars. Hook with a number.
- **Article → X long-form:** Pull the data + a stance. 800–1,500 chars. Sentence-broken paragraphs.
- **Article → X thread:** Only if the article has 4–6 genuinely sequential beats. Otherwise long-form post.
- **Article → Reddit:** Total rewrite into first-person experience. Original framing required (don't link the article, *re-explain* in the platform's voice). Disclose authorship.
- **Article → Product Hunt:** Doesn't apply. Product Hunt is a launch event, not a content distribution channel.
- **Article → Newsletter (Substack/Beehiiv):** Lead with the *one* finding that's most personally interesting to you. Add a paragraph of behind-the-scenes context the article didn't include. Subject line is a fresh hook, not the article headline. Single primary CTA.
- **Article → Medium:** Re-frame as a personal essay. Open with stake, add personal scenario, keep the data. Set canonical URL back to your blog. Without canonical, expect ~65% organic-traffic drop on the original over 6 months.
- **Article → Hacker News:** Submit *only* the original research/data piece, with the article's own title (no editorializing). One submission per quarter, max. Don't ask for upvotes anywhere.
- **Article → Short-video (TikTok/Reels/Shorts):** Pull *one* finding. Build a 21–34s script (Hook → Problem → Solution → CTA). Visual-first text hook in first 0.5s. Disclose AI involvement if synthetic media of real people is used.
- **Article → Threads/Bluesky/Mastodon:** Threads — single contrarian sentence with "reasons in reply." Bluesky — niche-expert observation; lean technical. Mastodon — start with `#introduction` if new; CW long posts; alt-text every image; CamelCase hashtags.
- **Article → Quora:** Find a *perfect-match* high-view question. Open with credentials. 250–600 words. Don't link to the source article in-line.
- **Article → Indie Hackers:** Only if the article is a *milestone* (revenue, product) post. Rewrite into the canonical format (title with $ and time, vulnerable backstory, numbers, lessons, what's next, community question).
- **Article → Dev.to / Hashnode:** Set canonical URL back to your blog. Add a TL;DR, "what you'll learn" bullets, working code blocks (≥30% of visible content for tutorials), CodeSandbox/StackBlitz embed when possible.
