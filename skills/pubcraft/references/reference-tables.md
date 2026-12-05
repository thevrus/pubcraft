# Cross-platform reference tables

Use these tables for fast lookups during routing decisions. They summarize content already covered in the per-platform reference files; the per-platform sections remain authoritative on conflict.

## AI-content policy and community sentiment (April 2026)

| Platform | Platform policy | Detection | Community sentiment |
|---|---|---|---|
| Substack | Allowed; deboosted on Notes if obvious | None automated | Mixed (anti in literary/journo niches) |
| Beehiiv | Allowed and tooled (built-in AI writer) | None | Neutral |
| Medium | AI-only earning is bannable | Boost-editor judgment | Strongly anti AI-prose |
| Hacker News | Allowed but flagged | Community flagging | Strongly anti |
| TikTok | Mandatory disclosure for realistic AI; deepfakes of real people banned | C2PA + auto-detect; 1.3B+ auto-labeled | Mixed |
| Instagram Reels | Auto-labels via C2PA | Automated | Mixed |
| YouTube Shorts | Mandatory toggle for realistic AI | Manual + automated | Mixed |
| Threads | Auto-labels via Meta C2PA | Automated | Moderate |
| Bluesky | No platform AI labeling; community-driven | None | Strongly anti |
| Mastodon | Instance-by-instance; many ban AI art | Manual reporting | Strongly anti |
| Quora | Mixed (Quora itself uses Poe bots); user-AI must disclose | Spam detection | Anti and fatigued |
| Indie Hackers | Allowed with disclosure | None | Anti AI-prose, pro AI-products |
| Dev.to | Allowed with disclosure norm | None | Strongly anti hallucinated code |
| Hashnode | Allowed; AI features built in | None | Skeptical |
| LinkedIn | Allowed; classifier deboosts generic AI patterns | Automated classifier | Anti AI-prose |
| X (Twitter) | Allowed; Grok layer reads every post | Automated (sentiment) | Mixed |
| Reddit | Allowed; subreddit-by-subreddit | AutoMod + community | Strongly anti in most subs |
| Product Hunt | Allowed; doesn't affect featuring | None | Skeptical of AI-only products |

**EU AI Act Article 50 (applies from Aug 2, 2026):** a publisher serving EU readers must label AI-generated text published to inform the public on matters of public interest, unless it had human review or editorial control and a person holds editorial responsibility (spell-check or grammar fixes do not count). Deepfake-style synthetic media must be labeled regardless. Non-compliance: up to €15M or 3% global turnover. The Digital Omnibus (Regulation (EU) 2026/1744) gave only a grace period to Dec 2, 2026 for Art. 50(2) marking by providers of generative systems already on the market; it has ended (as of Dec 2026). The Code of Practice on marking and labelling (final, Jun 10, 2026) is voluntary. This is a *publisher* obligation, so apply it regardless of whether the platform itself enforces. See `compliance.md` § "AI-content disclosure regimes" for sources.

**California SB 942 AI Transparency Act (operative Aug 2, 2026; AB 853 moved it from Jan 1, 2026):** generative-AI providers with over 1M monthly users must offer a free AI detection tool and embed latent provenance disclosures in AI-generated image, video, and audio. AB 853 adds large-platform duties from Jan 1, 2027 and capture-device duties from Jan 1, 2028. The duties fall on providers, platforms, and device makers, not ordinary publishers, but stripping provenance data from AI media is risky and should be avoided. See `compliance.md` § "AI-content disclosure regimes."

**JUMBF stripping caveat:** LinkedIn, X, Bluesky, Threads, and most chat platforms strip JUMBF-encoded C2PA marks on upload, so a TikTok or YouTube artifact that ships compliant at source becomes unmarked when reposted. Apply disclosure per redistribution platform; embed-only is structurally insufficient on any platform that strips JUMBF. The hybrid pattern is: embed at source + burn-in visible label + canonical-URL sidecar manifest.

## Effort-investment priority (April 2026, honest take)

**Definitely worth the effort:**
- Beehiiv or Substack (own audience).
- Hashnode-on-your-domain + Dev.to (developer audience).
- Bluesky (technical / journo / B2B SaaS targeting devs).
- Hacker News (one shot per quarter, original work only).
- Indie Hackers (milestone posts only).
- Short-video (TikTok / Reels / Shorts) — pick 1 primary, 2 secondary based on audience.
- LinkedIn (B2B; document carousels and named-scenario teardowns).
- X (Premium required for serious creators in 2026).
- Reddit (highest leverage *if* the subreddit decision tree is followed).

**Selectively worth it:**
- Medium — only for credentialed essayists; not as a content-mill side hustle.
- Threads — only as cross-post from Instagram; not a dedicated strategy.
- Mastodon — only for open-source / academic / privacy-conscious audiences; *not* for brand marketing.
- Product Hunt — only when there's a real launch event.

**Largely not worth it as a primary channel:**
- Quora — declining; cross-post only when a perfect long-tail question exists with high view count.

## Format quick-reference

| Platform | Body limit | Optimal length | Hero/cover image | Native video |
|---|---|---|---|---|
| Substack post | none | 800–2,500 words (paid) / 300–800 (free) | 1456×816 | up to 90 min audio/video |
| Substack Notes | ~5,000 chars | 280–500 chars | 1080×1080 | 60s |
| Beehiiv post | none | 600–1,500 words | 1200×600 | n/a (embed) |
| Medium article | none | 1,200–2,000 words | 1500×750 | embed only |
| HN submission | 80-char title | n/a (link) | n/a | n/a |
| HN comment | none | 2–6 sentences | n/a | n/a |
| TikTok | 2,200-char caption | 21–34s video | n/a | up to 10 min |
| Reels | 2,200-char caption | 7–30s (reach) / 30–60s (educational) | n/a | up to 3 min |
| YouTube Shorts | 100-char title, 5,000-char description | 50–60s | 1280×720 thumb | up to 3 min |
| Threads | 500 chars | 1 strong sentence | n/a | vertical native |
| Bluesky | 300 chars | full | up to 4 images | up to 60s |
| Mastodon | 500 chars (default) | full + CW for long | up to 4 attachments | up to 60s (instance-dep) |
| Quora answer | none | 250–600 words | embed | embed |
| Indie Hackers post | none | 600–1,800 words | 1200×630 | embed |
| Dev.to | none | 800–2,000 words (tutorials) | 1000×420 | embed |
| Hashnode | none | 1,200–2,500 words (tutorials) | 1200×630 | embed |
| LinkedIn text | 3,000 chars | 1,300–1,900 chars | 1200×627 | up to 10 min |
| LinkedIn carousel | n/a | 5–10 slides | 1080×1350 portrait | n/a |
| X single post | 280 chars | 240–270 chars | up to 4 images | up to 2 min 20s |
| X long-form (Premium) | 25,000 chars | 800–2,500 chars | up to 4 images | up to 3 hr |
| Reddit post | 40,000 chars | 200–800 words (most subs) | inline | inline |
| Product Hunt tagline | 60 chars | < 60 chars | n/a | n/a |
| Product Hunt description | 260 chars | < 260 chars | n/a | n/a |
