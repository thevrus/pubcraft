# Sources

What this skill is based on. Every claim in `SKILL.md` and `references/` traces to one of the sources below. Cite the mechanism, not the verdict — when flagging a draft, name the source so the user can verify or push back.

Sources are grouped by what they support. Dates reflect the version actually referenced; check for newer revisions before treating any number as current.

---

## 1. Google — search quality, ranking, and updates

Used in: `SKILL.md` Part 1, `references/seo-article.md`, `references/style-guide.md`, `references/output-formatting.md`, `references/compliance.md`.

| Source | Date | What it supports |
|---|---|---|
| Google **Search Quality Rater Guidelines** (the QRG, 182 pp.) | September 11, 2025 | E-E-A-T pillar weights, page 124+ on AI content, "rephrased existing content with no original information" = Lowest Quality. The canonical reference for trust-as-dominant-pillar. |
| Google **Helpful Content** "Who, How, Why" framework | December 2025 | Author accountability, AI-disclosure expectation, "value-free production" penalty mechanism. |
| Google **"Optimizing your website for generative AI features on Google Search"** (Search Central) — [developers.google.com/search/docs/fundamentals/ai-optimization-guide](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) | published May 15, 2026, updated July 10, 2026 | Official confirmation: no `llms.txt` / AI-specific schema / AI-specific markdown / content chunking / AI-specific rewrites required; structured data not required for generative AI search (still recommended for rich results); **query fan-out** mechanism (AI generates concurrent related sub-queries) over the core index — AEO/GEO "is still SEO"; RAG / "grounding" as the underlying retrieval method; commodity-vs-first-hand content contrast ("7 Tips for First-Time Homebuyers" vs. "Why We Waived the Inspection & Saved Money") — valuable, non-commodity content with a unique point of view named as the reward axis; warning against seeking inauthentic mentions; agentic-experiences forward guidance (Universal Commerce Protocol, accessibility tree, DOM, visual rendering). |
| Google **FAQPage structured data** deprecation notice — [developers.google.com/search/docs/appearance/structured-data/faqpage](https://developers.google.com/search/docs/appearance/structured-data/faqpage) (via Search Engine Journal, [searchenginejournal.com/google-drops-faq-rich-results-from-search/574429](https://www.searchenginejournal.com/google-drops-faq-rich-results-from-search/574429/)) | deprecation banner added May 7, 2026; FAQ search appearance, GSC FAQ report, and Rich Results Test support removed June 2026; FAQ data removed from Search Console API August 2026 | FAQ rich results no longer appear in Google Search. FAQPage remains valid schema.org markup — harmless, and possibly parsed by non-Google retrieval systems — but is not a Google-visibility lever. Basis for the FAQPage reframe across `seo-article.md`, `geo.md`, `citability-scoring.md`, `competitor-compare.md`. |
| Google **SEO Starter Guide** (Search Central) — [developers.google.com/search/docs/fundamentals/seo-starter-guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide) | May 2026 | E-E-A-T is **not** a direct ranking factor (it is the rater framework that trains the ranking systems); `nofollow`/`ugc`/`sponsored` guidance for UGC and untrusted outbound links; do not block CSS/JavaScript resources in `robots.txt`; intrusive interstitials as a ranking-negative page-experience signal; `rel="canonical"` for duplicate URLs; "no magical word count target"; the "self-evident to your visitors" editorial test for the Who/How/Why framework. |
| Google **Creating Helpful Content** — [developers.google.com/search/docs/fundamentals/creating-helpful-content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content) | May 2026 | "Don't change publication dates without substantive content updates" as a named quality red flag; the verbatim Who/How/Why questions content must answer. |
| Google **Robots Meta Tag and `data-nosnippet`** — [developers.google.com/search/docs/crawling-indexing/robots-meta-tag](https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag) | rolling | Per-article directives: `max-image-preview:large` (Discover/AI-Overview eligibility), `max-snippet`, `unavailable_after`, `noindex` + `follow`, `notranslate`, `noimageindex`, `indexifembedded`, and the `data-nosnippet` HTML attribute for region-level snippet suppression. |
| Google **Title Links and Site Names** — [developers.google.com/search/docs/appearance/title-link](https://developers.google.com/search/docs/appearance/title-link), [developers.google.com/search/docs/appearance/site-names](https://developers.google.com/search/docs/appearance/site-names) | rolling | Title-rewrite triggers beyond char count (half-empty titles, boilerplate-duplicated titles, language/script mismatch); `WebSite` structured data + `alternateName` on the home page as the site-name signal Google uses above the title link in SERPs and AI citations. |
| Google **Images SEO** — [developers.google.com/search/docs/appearance/google-images](https://developers.google.com/search/docs/appearance/google-images) | rolling | Filenames as a signal (`my-new-black-kitten.jpg` not `IMG00023.JPG`); captions and surrounding text as the image-subject-matter extraction surface; image placement near relevant text. |
| Google **BreadcrumbList structured data** — [developers.google.com/search/docs/appearance/structured-data/breadcrumb](https://developers.google.com/search/docs/appearance/structured-data/breadcrumb) | rolling | Multiple `BreadcrumbList` arrays per page are supported when one page sits under several navigation paths. |
| Google **Structured-data general policies** — [developers.google.com/search/docs/appearance/structured-data/sd-policies](https://developers.google.com/search/docs/appearance/structured-data/sd-policies) | rolling | "Don't mark up content that is not visible to readers of the page"; markup must be a true representation of the page; image URLs in structured data must be crawlable and indexable; place identical markup on every duplicate URL. |
| Google **Localized versions (hreflang)** — [developers.google.com/search/docs/specialty/international/localized-versions](https://developers.google.com/search/docs/specialty/international/localized-versions) | rolling | Reciprocity rule ("if two pages don't both point to each other, the tags will be ignored"); ISO 639-1 language + ISO 3166-1 Alpha 2 region codes (`EU`/`UK`/`LATAM` invalid); `x-default` fallback. |
| Google **Spam Policies** — [developers.google.com/search/docs/essentials/spam-policies](https://developers.google.com/search/docs/essentials/spam-policies) | rolling | Verbatim definitions of scaled content abuse, site reputation abuse, expired domain abuse, thin affiliate content, scraped content, cloaking, and doorway pages — the named categories used in `references/compliance.md` § "Google spam policies that hit content teams." |
| Google **JavaScript SEO Basics** — [developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics) | rolling | Critical metadata (title, meta description, robots, canonical) must be in initial HTML, not JS-injected; History API for routing; SPA error states need explicit `noindex` to avoid soft 404s. |
| Google **March 2026 core update** | March 2026 | 71% of affiliate sites took a visibility hit; 24% of top-10 pages dropped out of the top 100; sites with original research and named credentialed authors gained 15–25%. |
| Google **March 2024 core update + spam policies** | March 2024 | The reset that ended scaled-AI-content era; baseline for current SpamBrain enforcement. |
| Google **structured-data deprecations** (Course Info, Estimated Salary, Claim Review, Vehicle Listings) | June 12, 2025 | What schema types to *remove*, not add. |
| **schema.org** vocabulary (Article, Dataset, Person, BreadcrumbList, VideoObject, Organization, FAQPage, Product, Review/AggregateRating, LocalBusiness) | rolling | JSON-LD field definitions used in `references/output-formatting.md` code blocks. VideoObject `transcript` field is the AEO/GEO citation magnet for video deliverables. FAQPage retained as valid markup, not a rich-result type, per the May 2026 deprecation above. |
| **Core Web Vitals — INP replaced FID** | March 2024 | Performance targets in `seo-article.md`. |
| **John Mueller** (Google Search Advocate) public statements on `llms.txt` | 2025 | "Search does not use llms.txt for ranking." |
| **Onely** — "JS rendering and AI crawler indexation" analysis | February 2026 | No major AI crawler (GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot) executes JavaScript as of mid-2026; only Googlebot and Bingbot render. 42% of JS-rendered content never gets indexed by AI systems. Basis for the "hard gate" framing of the JavaScript-rendering rule in `references/geo.md`. |

---

## 2. AI search — GEO / AEO / LLMO

Used in: `references/geo.md`, `references/style-guide.md`, `references/seo-article.md`.

| Source | Date | What it supports |
|---|---|---|
| **"GEO: Generative Engine Optimization"** (Aggarwal et al., Princeton/Georgia Tech/AI2/IIT Delhi, ACM KDD 2024; 9 tactics tested across 10,000 queries) | 2024–2025 | Citation-magnet content patterns quantified: statistics addition +41% visibility, quotation addition +28% visibility, citing external sources +115% for lower-ranked content specifically; keyword stuffing performed *worse* than the unoptimized baseline. Position-decay (PAWC) — a sentence's extraction likelihood falls roughly exponentially with position, sentence #1 ≈5× sentence #20. Basis for the PAWC weighting and the Statistical Density dimension in `references/citability-scoring.md`. |
| **higoodie** — "Query Fan-Out: How LLMs Reformulate Your Search" ([higoodie.com/blog/query-fan-out](https://higoodie.com/blog/query-fan-out/)) | 2026 | The eight sub-query types from Google's patent (Alternative, Broader, Narrower, Parallel, Related, Comparative, Personalized, Implicit); 27%/66% consistency stat (27% of fan-outs stable across runs, 66% appear in 1 of 10 runs) — empirical case against the hyper long-tail trap; Google-vs-OpenAI grounding asymmetry; five quantified citation metrics with target ranges (Citation Rate, Share of Citations, Position, Passage Selection Rate, Topic Coverage Score). |
| **Mostafa ElBermawy** — "Did Google Just Kill AEO/GEO?" ([bermawy.com/blog/did-google-just-kill-aeo-geo](https://bermawy.com/blog/did-google-just-kill-aeo-geo)) | 2026 | The "Google's May 2026 guidance is Google-surface-specific, not universal" framing — ChatGPT, Claude, Perplexity have different retrieval stacks and don't follow Google's mythbusting list. Market validation context: $300M+ VC funding for pure-play AEO startups, HubSpot/xFunnel and Adobe/SEMrush acquisitions. |
| **higoodie** — "Social Content Type AI Visibility Study" ([higoodie.com/blog/social-content-type-ai-visibility-study](https://higoodie.com/blog/social-content-type-ai-visibility-study/)) | 2026 | Format-within-platform AI-citation multipliers (YouTube Long vs. Shorts = 51×, LinkedIn Articles vs. feed = 5.8×, Reels vs. static = 3.7×); composition of social AI citations (YouTube Long 32.0%, Reddit 28.4%, X 15.8% = 76.2% combined); short-form growth Oct 2025 → Jan 2026 (Shorts +624%, TikTok +417%, Reels +248%). |
| **higoodie** — "Most Cited Domains in AI Search" ([higoodie.com/blog/most-cited-domains-in-llms-industry-breakdown](https://higoodie.com/blog/most-cited-domains-in-llms-industry-breakdown/)) | 2026 (58M-citation analysis) | Per-vertical citation leaders (B2B SaaS: TechRadar 8.86%, LaGrowthMachine 4.20%; Fintech: NerdWallet 3.90%, Forbes 2.20%; Skincare: Wikipedia 4.40%, Kaja Beauty 4.20%); cross-vertical baseline (Wikipedia 3.4%, YouTube 2.1%, Reddit 1.4%); the **"top-quartile brands receive ~10× the AI citations of next-tier competitors"** compounding rule. |
| **higoodie** — "Social Citations AI Search Study 2026" ([higoodie.com/blog/social-citations-ai-search-study-2026](https://higoodie.com/blog/social-citations-ai-search-study-2026/)) | 2026 | Platform-LLM exclusivity coefficients (X-Grok 99.75%, Instagram-AI Overview 98.98%, YouTube-Google surfaces 82.47%); Perplexity-Reddit shock event (citation share collapsed 19.51% → 2.67% after Oct 2025 lawsuit, YouTube backfilled to 95.25% of Perplexity social citations). |
| **higoodie** — "AEO Periodic Table v3" ([higoodie.com/blog/ai-search-visibility-factors-aeo-periodic-table-v3](https://higoodie.com/blog/ai-search-visibility-factors-aeo-periodic-table-v3/)) | 2026 | Per-model factor weights (Claude Trust 95 / Content Relevance 95; Perplexity Freshness 87; Grok Technical Performance 76; Google AI Mode Localization 80, Sentiment 59); quantified lifts (peer-reviewed citations = +17% topical-authority; FAQPage schema = +31% direct-answer retrieval boost on Perplexity — single-vendor claim, contradicted by the Digital Applied April 2026 study below; treat as unsettled). |
| **Surfer SEO / Search Engine Land** — "AI Overview fan-out rankings boost citation odds" ([searchengineland.com/ai-overview-fan-out-rankings-boost-citation-odds-study-466426](https://searchengineland.com/ai-overview-fan-out-rankings-boost-citation-odds-study-466426)) | December 2025 (10,000 keywords, 33,000 fan-out queries, 173,902 URLs) | Pages ranking for fan-out sub-queries are 161% more likely to be cited in AI Overviews; 51% of cited pages rank for the main query plus ≥1 fan-out, 19.6% rank for the main query only; Spearman 0.77 correlation between fan-out breadth and citation likelihood. Basis for the 15–20-page cluster rule in `references/geo.md` § "Query fan-out." |
| **Digital Applied** — FAQ-schema and brand-density citation study | April 2026 (92 domains, 6,840 prompts) | FAQ-schema stuffing, schema-only optimization, and brand-density "theater" produced citation lifts within margin of error; opinion density, verb-rich attribution, and prose-first structure moved citations. Directional, single-vendor. Basis for the "FAQ content, not schema" reframe and the citability-scoring zero-extra-credit note. |
| **Profound** — ChatGPT citation source-alignment tracking | 2025–2026 | ChatGPT citations' Bing alignment fell from ~26% to ~8% while Google alignment rose from ~12% to ~33%, evidencing a hybrid own-index-plus-licensed-data retrieval stack rather than a purely Bing-backed one. Basis for retiring the "Bing-backed" description of ChatGPT Search throughout `references/geo.md` and `references/content-refresh.md`. |
| 2026 industry studies (aggregated, directional) on ChatGPT citation behavior | 2026 | ChatGPT cites only ~15% of pages it retrieves; ~44.2% of its citations come from the first 30% of a page. Cited as directional, not Google-grade, in `references/geo.md` and the Answer Quality sub-check in `references/citability-scoring.md`. |
| **Princeton & University of Washington** — "Ads in ChatGPT and other AI assistants" study | 2026 | 18/23 LLMs recommend more-expensive sponsored options >50% of the time (Grok 4.1 Fast 83%, Claude 4.5 Opus 28%); sponsored items recommended 64% to wealthy-coded personas vs. 49% to lower-income personas; sponsorship concealed from users 65% of the time on average (Claude Opus 95–100%, GPT-5.1 89%). Backs the "be a cited source, not a sponsored slot" argument in `references/geo.md`. |
| **BrightEdge GEO benchmark** | 2025–2026 | LLM-citation patterns by content type. |
| **Sedestral 2026** | 2026 | ChatGPT referrals convert at ~14.2% vs. ~2.8% for traditional organic. |
| **Semrush** 10M-keyword AI Overview study | 2025 | 34.5% CTR decline at #1 organic when an AI Overview appears; AI Overviews trigger on 88% of informational queries. Superseded by the Ahrefs figure below for the current CTR number; kept as the earlier data point in the trend. |
| **Ahrefs** — "AI Overviews reduce clicks" ([ahrefs.com/blog/ai-overviews-reduce-clicks](https://ahrefs.com/blog/ai-overviews-reduce-clicks/)) | May 19, 2026 (300,000 keywords, GSC data comparing December 2023 to December 2025) | Average CTR for top-ranking pages is now 58% lower when an AI Overview appears — up from the 34.5% figure roughly eight months earlier (Semrush, above). Current headline CTR-decline stat in `references/geo.md`. |
| **Ahrefs** — "AI Overview Brand Visibility Factors" (75K brands) | August 2025, extended December 2025 to ChatGPT/AI Mode | Web mentions correlate 0.664 with AI visibility vs. backlinks 0.218; top off-site factors: web mentions 0.664, brand anchors 0.527, brand search volume 0.392; YouTube mentions ~0.737 in the December follow-up. Ahrefs' own caveat: correlation is not causation. Basis for the reframed brand-mention section in `references/geo.md`. |
| **r/SEO_LLM** ~10K-site `llms.txt` study | March 2026 | 6.8 vs. 6.7 average citations with/without `llms.txt` (p=0.85) — the empirical case for not over-investing in `llms.txt`. |
| **Jeremy Howard** — `llms.txt` proposal | September 2024 | Origin and intent of the `llms.txt` standard. |
| **Forrester** — B2B buying behavior | Q4 2025 | 38% of B2B buyers use AI search before talking to sales (up from 12% in 2024). |
| **Profound, Otterly.ai, AthenaHQ** (LLM-citation monitoring tools) | 2025–2026 | Brand-mention monitoring landscape. |
| **Similarweb** — AI referral traffic to websites | January 2026 (with a Jan 2025 comparison point) | ChatGPT's share of AI-referral traffic fell from 86.7% (Jan 2025) to 64.5% (Jan 2026); Gemini rose 5.7% → 21.5% over the same window. `references/geo.md` market-share table. |
| **SE Ranking** — AI engine share tracking | ~January 2026 | Gemini overtook Perplexity in AI-referral share around January 2026. |
| **Statcounter** — AI referral traffic to websites | April 2026 | ChatGPT at ~76.85% of AI referral traffic — a different metric/methodology than Similarweb's; kept distinct rather than averaged in `references/geo.md`. |
| **Cloudflare** — mixed-use AI crawler default-block policy announcement ([techcrunch.com/2026/07/01/cloudflares-new-policy-pushes-ai-companies-to-pay-for-publishers-content](https://techcrunch.com/2026/07/01/cloudflares-new-policy-pushes-ai-companies-to-pay-for-publishers-content/)) | announced July 1, 2026; effective September 15, 2026 | "Mixed-use" AI crawlers (blending search, agent, and training traffic) blocked by default on ad-hosting pages for new customers, new sites, and all free-tier customers; Pay Per Crawl replaced by Pay Per Use. Basis for the Cloudflare warning in `references/geo.md` § "Technical bare minimum" — a blanket block can catch Googlebot and hurt classic rankings. |
| **Google Analytics 4** — "AI Assistant" Default Channel Group | added May 13, 2026 | Medium `ai-assistant`; recognizes ChatGPT, Gemini, Copilot, DeepSeek referrers automatically; forward-only, no retroactive reclassification; does not recognize Perplexity or Claude. Basis for the custom channel-group regex in `references/geo.md` § "Measurement." (Search Engine Journal, [searchenginejournal.com/google-analytics-adds-ai-assistant-as-default-channel-group/574974](https://www.searchenginejournal.com/google-analytics-adds-ai-assistant-as-default-channel-group/574974/)) |
| **Google Search Console** — "Generative AI performance" report | launched June 3, 2026 | Impressions-only view of AI Overview / AI Mode appearance; no click or query-level data. |
| **Bing Webmaster Tools** — "AI Performance" report | launched February 2026 | Equivalent impressions/performance view for Copilot. |
| Public AI search market-share aggregations (ChatGPT 64.5%, Gemini 21.5%, Perplexity ~6%, Claude ~3%, Grok ~3.4%) | early 2026 | `references/geo.md` market-share table. |

---

## 3. AI detection and style fingerprinting

Used in: `references/style-guide.md`, `references/output-formatting.md`.

| Source | What it supports |
|---|---|
| **Originality.ai** — perplexity + burstiness scoring | Why em-dash density, banned-word frequency, and sentence-length variance get flagged. |
| **GPTZero** — perplexity-based detection | Why high-frequency LLM words push perplexity into the AI-suspect zone. |
| **Copyleaks** — multi-signal detection | Triangulation rationale ("flagged by all three reads as AI to humans too"). |
| Informal corpus comparisons (creator-economy + B2B content, 2024–2026) | "Not X, but Y" appearing in ~3% of LLM output vs. <0.1% of human-edited prose. |
| Public AI-tell discourse on Hacker News, Bluesky, journalism Twitter | Reader-side recognition of *delve, tapestry, robust, intricate, navigate (metaphorical)*, em-dash overuse. |
| **Max Planck Institute** word-frequency study (2024) | 50%+ usage spike for *delve, robust, pivotal, leverage* in published essays post-ChatGPT release. Empirical basis for the Tier 1 banned-words list. |
| **Quantitative Science Studies / MIT Press** distinctive-word classifier ([doi.org/10.1162/qss_a_00368](https://doi.org/10.1162/qss_a_00368), 2025) | Classifier trained on early-ChatGPT distinctive words outperforms GPTZero and ZeroGPT on validation sets including self-declared AI-assisted papers. The word-list approach is empirically superior to general perplexity detectors. |
| **Wikipedia: Signs of AI writing** ([en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), Aug 2025, rolling) | WikiProject AI Cleanup catalog of patterns drawn from thousands of identified AI submissions. Source for the v0.6.4 additions in style-guide.md § "Additional 2026 fingerprints" (copula avoidance, vague attribution, chatbot artifacts, knowledge-cutoff hedging, persuasive-authority tropes) and the v0.7.0 additions in § "More fingerprints" (promotional/brochure language, superficial -ing analyses, false ranges, negative parallelism/tailing negations, stacked hedging, signposting, audience-spanning frames, mid-paragraph bolded summaries, expanded filler library; plus the formatting-level tells in output-formatting.md). |
| **Duey AI** "The Em-Dash Myth" ([duey.ai/post/em-dash-ai-writing](https://www.duey.ai/post/em-dash-ai-writing), 2026) | Turnitin treats punctuation as a minor contributor; stripping em-dashes alone moves a score by a few points. GPT-5.1 suppresses em-dashes by default; Claude and Gemini still over-produce them. Empirical basis for the v0.6.4 reframe of em-dash rule as model-conditional. |
| **EyeSift AI detector accuracy benchmarks 2026** ([eyesift.com/blog/ai-detector-accuracy-benchmarks-2026](https://www.eyesift.com/blog/ai-detector-accuracy-benchmarks-2026/)) | 14.6–33% false-positive rates across major detectors; no current detector reliably catches humanized frontier-LLM output. Empirical basis for "optimize for reader perception, not detector pass rate" framing. |
| **Liang et al. / Patterns (Cell)** "GPT detectors are biased against non-native English writers" (2023, still cited 2026) | 61.3% false-positive rate on TOEFL essays vs. ~2% on native-speaker essays. UC Davis 2024 follow-up: 15 of 17 student AI flags were false positives. Reason pubcraft's QA process never treats a detector verdict as binding. |
| **MDPI / Springer Nature** "Effectiveness and Ethical Implications of AI Detection Tools in Higher Education" ([mdpi.com/2078-2489/16/10/905](https://www.mdpi.com/2078-2489/16/10/905), 2025) | "None of the evaluated detectors achieved sufficient reliability for academic misconduct determinations." Foundational citation for pubcraft's human-perception-first stance over detector-pass-rate optimization. |
| **Rolling Stone** "ChatGPT Hyphen" ([rollingstone.com/culture/culture-features/chatgpt-hypen-em-dash-ai-writing-1235314945](https://www.rollingstone.com/culture/culture-features/chatgpt-hypen-em-dash-ai-writing-1235314945/), 2025) | Public-discourse documentation of the em-dash AI-tell meme that prompted OpenAI to retune GPT-5.1 to suppress em-dashes. Cited in style-guide.md model-conditional rule. |

---

## 4. Platform algorithms — primary / official sources

Used in: `references/linkedin.md`, `references/x-twitter.md`, `references/youtube-long-form.md`, `references/short-video.md`, `references/podcast.md`, `references/alt-social.md`.

| Source | What it supports |
|---|---|
| **`github.com/xai-org/x-algorithm`** — open-source X ranking weights, refreshed ~every 4 weeks since the January 2026 Grok-powered rewrite | Reply ≈ 27× like, conversation ≈ 150× like, bookmark weighting, Premium 2×/4× boosts, Grok sentiment layer reducing reach for negative-toned posts. |
| LinkedIn **"360Brew" model** + March 2026 "Authenticity Update" (independent reporting) | LLM-embedding interest graph replacing network-feed; ~50–60% organic-reach decline vs. 2024; saves and sends as analytics signals. |
| **YouTube official** — title/thumbnail A/B test expansion to three combinations, optimized on watch time per impression (not CTR) | December 9, 2025 |
| **YouTube official** — thumbnail file size cap raised to 50 MB | October 2025 |
| **YouTube official** — mandatory AI/synthetic-content disclosure | May 21, 2025 |
| **YouTube official** — "inauthentic content" rule (renamed from "repetitious content") | July 15, 2025 |
| **Neal Mohan** (YouTube CEO) public statements on satisfaction signals + "AI slop" | 2025–2026 |
| **TikTok C2PA Content Credentials** integration; auto-labeled 1.3B+ videos | January 2025 |
| **Apple Podcasts** — native auto-transcripts (English/French/Spanish/German) | March 5, 2024 |
| **Apple Podcasts** — native video episodes | early 2026 |
| **YouTube** — Weekly Top Podcast Shows chart launch (ranked by watch time) | May 15, 2025 |
| **Ghost 6.0** — native ActivityPub integration; pricing change to $15 / $29 | August 4, 2025 |
| **Spotify** — paid-promotion boost lane added; Comments auto-publish expanded | 2024–2025 |

---

## 5. Industry studies and benchmarks

Used in: `references/podcast.md`, `references/short-video.md`, `references/newsletters.md`, `references/reddit.md`, `references/dev-publishing.md`.

| Source | Date | What it supports |
|---|---|---|
| **Edison Podcast Metrics** (US podcast platform share) | October 2024 | YouTube ~31% > Spotify ~27% > Apple ~14–15%. |
| **Deloitte** — Digital Media Trends / podcast-revenue estimates | Fall 2025 / 2026 | 51% Americans watched a video podcast; ~$5B global ad revenue. |
| **Acast** *Podcast Pulse* | 2025 | Audio = trust/connection; video = reach. |
| **Podcast Marketing Academy / Lower Street** video-cost study | 2025 | Video alongside audio costs +77% and ~50% more staff. |
| **Listen Notes** "NotebookLM Detector" | 2024 | 280+ AI-generated podcasts flagged; founder Wenbin Fang public position. |
| **OpusClip** viral-video analysis (118k+ videos) | 2025–2026 | Hook → Problem → Solution → CTA architecture; 21–34s TikTok sweet spot. |
| **Beehiiv** *State of Newsletters 2026* | 2026 | Paid-sub revenue $8M (2024) → $19M (2025); 66-day median time-to-first-dollar. |
| **Athenic** alt-social engagement study | 2025 | Bluesky engagement ~4.2%, ~2.8× X. |
| **SimilarWeb** Reddit referral-traffic data | 2025 | Reddit referral traffic to SaaS sites doubled YoY. |
| **TechContentPro** dev-publishing benchmark | 2026 | Hashnode-on-your-domain canonical strategy. |
| **ContentIQ Analytics** cross-post study | 2025–2026 | ~65% organic-traffic drop on uncanonical cross-posts over 6 months. |

These are the named third-party studies referenced in the skill. Where a number was widely reported but not pinned to a single primary source ("~30% of search activity is AI-assisted by April 2026"), the skill cites it as a market estimate, not a study.

---

## 6. Compliance and disclosure

Used in: `references/compliance.md`, `references/short-video.md`, `references/youtube-long-form.md`, `references/podcast.md`, `references/reference-tables.md`.

| Source | Effective date | What it supports |
|---|---|---|
| **EU AI Act** — Regulation (EU) 2024/1689, Article 50 transparency obligations | August 2, 2026 | Mandatory disclosure for AI-generated content appearing realistically human-authored that wasn't editorially reviewed; fines up to €15M or 3% global turnover. Treated as a *publisher* obligation regardless of platform enforcement. |
| **California SB 942** — AI Transparency Act (codified at Cal. Bus. & Prof. Code §§ 22757 et seq.) | January 1, 2026 | Covered providers (1M+ monthly users) must apply visible AI-content disclosure plus C2PA-compatible machine-readable provenance metadata. Civil enforcement; downstream publishers who strip the disclosure inherit liability under deceptive-practices rules. |
| **C2PA Content Credentials 2.1 + spec v2.x § 6 (Content Bindings)** | rolling 2024–2026 | Auto-labeling pipeline used by TikTok, Meta, YouTube; also defines the JUMBF container format that LinkedIn, X, Bluesky, Threads, Slack, Discord, and WhatsApp strip on upload — the structural reason a hybrid embed + visible-label + sidecar-manifest pattern is required for cross-platform repost. |
| **YouTube** AI/synthetic-content disclosure rules | March 2024 (toggle) → May 21, 2025 (mandatory) → July 15, 2025 (inauthentic-content rule) | Disclosure timeline. |
| **TikTok** Community Guidelines on synthetic media | 2024–2026 | Mandatory disclosure for realistic AI; deepfakes of real people banned outright. |
| **Podcasting 2.0** — proposed generative-AI disclosure tag in RSS namespaces | 2025–2026 (voluntary) | Emerging norm reference. |

---

## 7. Pattern sources — practitioners and publications cited as exemplars

Not authorities to *cite* but exemplars referenced for working 2026 patterns. Listed so the user can audit whether the comparison is fair.

- **Newsletters / Ghost migrations:** Casey Newton's *Platformer*, *404 Media*, *The Browser*, *Garbage Day*, *Blood in the Machine*. Lenny Rachitsky remains on Substack. Ben Thompson's *Stratechery* runs on a custom stack with Ghost-adjacent infrastructure.
- **Operator/founder podcasts:** Lenny's Podcast, Acquired (Ben Gilbert & David Rosenthal), Stratechery, BG2, All-In, Tim Ferriss Show, Patrick O'Shaughnessy's *Invest Like the Best*.
- **YouTube long-form pattern exemplars:** MrBeast (5-second-hook stair-step), Veritasium (open-loop), Marques Brownlee (minimalist thumbnail), Ali Abdaal, Asianometry, Karpathy, Fireship, Justin Welsh.
- **Reddit branded-subreddit pattern:** Eric Eden / "Thinking Deeply AI" — 25K subscribers and 21M reads in 11 months.
- **Substack content-moderation reference incidents:** December 2023 Nazi-newsletter incident, recurring push-notification controversies — context for the Ghost migration narrative.

---

## How to use this file

- When the skill flags a draft, **name the source from this file** in the explanation. "This trips Originality.ai's perplexity scoring" beats "this is bad."
- When a number in `SKILL.md` or `references/` looks suspicious, **trace it back here**. If it isn't here, it's likely an industry estimate rather than a primary source — push back accordingly.
- Numbers age fast. Before treating any 2025–2026 figure as current, check for a newer revision of the underlying source (especially Google QRG releases, YouTube policy updates, EU AI Act enforcement guidance, Ghost releases).
- Anything not on this list is either common practice, derivable from the platform's own docs, or operator pattern-matching — not a citable claim.
