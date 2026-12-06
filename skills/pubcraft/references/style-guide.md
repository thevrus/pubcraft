# Anti-AI-slop style guide

This applies to **every** output produced by the skill — articles, social posts, scripts, captions. Load this reference at the start of any drafting task.

## Why this matters

Two distinct concerns are conflated and need separating:

1. **Algorithmic detection.** Google does not run a public binary "AI penalty." What it penalizes is *low-quality, unoriginal, ranking-motivated content* — which AI happens to produce by default. Generic AI prose loses because it lacks information gain and trust signals, not because a "delve" was detected.
2. **Reader perception.** Readers, journalists, and prospective clients *can* recognize AI slop. A YMYL brand reading as AI-generated is a trust catastrophe. Originality.ai, GPTZero, and Copyleaks use perplexity and burstiness as core signals. None are reliable enough for legal decisions, but a piece flagged by all three reads as AI to humans too.

Optimize for #2 and #1 takes care of itself.

**Voice-sample override.** A user-supplied voice sample overrides the style defaults in this file (including the em-dash cap and sentence-length guidance), except the fabrication and specificity rules. Override means match, not just permit: count the sample's em-dashes per 100 words and its sentence-length spread, write to roughly the same rate, and say in the delivery notes that the sample's em-dash rate replaced the house cap. See `references/article-pipeline.md` § Voice calibration.

## Banned words

These words are statistical fingerprints of LLM output. Hard-avoid:

**Tier 1 (strongest tells):** delve, tapestry, navigate (as a metaphor — fine when literal), realm, landscape (as a metaphor — fine when literal), pivotal, testament, elucidate, embark, underscore, harness, illuminate, unveil, intricate, multifaceted, robust, ecosystem (as a metaphor), cutting-edge, game-changer, ever-evolving.

**Tier 2 (moderate tells):** leverage (as a verb), seamless, comprehensive, crucial, essential (as filler), key (as filler — "a key consideration"), indeed, furthermore, moreover, additionally (in clusters), in essence, in conclusion, ultimately (as a transition), it's important to note, it's worth noting, it goes without saying, when it comes to, in today's [X] world, in the world of, in the realm of.

**Tier 3 (transition spam — fine in isolation, AI-ish in clusters):** Furthermore + Moreover + Additionally appearing within 200 words of each other.

## Banned structural patterns

**"Not just X, it's Y" construction.** "It's not just a tool — it's a movement." Hard ban. Strongest AI structural fingerprint in 2026.

**Tricolons (rule of three) in series.** "Fast, reliable, and affordable." Limit to one per article.

**Em-dash overuse.** Heavy em-dash use reads as machine-written to many readers. **Cap: one em-dash per ~500 words**, as a reader-perception and house-style rule (see "Why em-dash overuse is a model-conditional tell" below). Default to commas, periods, semicolons.

**Mirror Q+A rhetoric.** "But what does this mean? It means…" — sparingly, fine; as a recurring opener, a tell.

**Synonym cycling within close proximity.** AI varies word choice ("borrower… purchaser… aspiring owner…") more than humans do. If "X" is the right word, use "X" three times in a row.

**Comma-linked -ing modifiers.** "Rates rose, making affordability harder." Once or twice fine; as a tic, a fingerprint.

**Symmetrical conclusions** that summarize and end with a forward-looking platitude. Either say something new or stop.

**Bullet lists where every item is the same length and starts with the same part of speech.** Vary it or use prose.

## Additional 2026 fingerprints

Five patterns the prior style guide did not name, drawn from Wikipedia's "Signs of AI writing" catalog (WikiProject AI Cleanup, August 2025) and 2026 detector research. Each has stronger empirical support than the soft-aesthetic AI tells (title case, emoji decoration, hyphenated-pair overuse) which are skipped here.

**Copula avoidance.** "Gallery 825 serves as LAAA's exhibition space." "The platform stands as a foundation for innovation." LLMs substitute *serves as / stands as / functions as / represents / marks* where humans use plain *is* or *are*. Default to the copula. The longer construction is almost always padding without information gain.

**Vague attribution.** "Industry observers have noted...", "Experts believe...", "Critics argue...", "Several sources report...". If a source matters, name it (publication, person, date, link). If it doesn't, cut the attribution entirely. Anonymous-authority phrasing is one of the strongest "AI ghostwriter" tells in Wikipedia's catalog and triggers immediate reader skepticism in 2026.

**Chatbot conversational artifacts.** "Certainly!", "Great question!", "I hope this helps!", "Let me know if you'd like me to expand on any section.", "Here is a comprehensive overview of...". These survive copy-paste from chat into published drafts. Hard-delete on sight. There is no scenario where they belong in a published article, newsletter, or social post.

**Knowledge-cutoff hedging.** "As of my last training update...", "While specific details are limited based on available information...", "Based on what's publicly available...". These are model artifacts disguised as journalistic caution. Either find the fact or omit the sentence; never publish the hedge.

**Persuasive-authority tropes.** "At its core,", "In reality,", "The real question is...", "What really matters is...", "Fundamentally,", "The heart of the matter is...". LLMs use these to manufacture depth before saying something ordinary. The rule: if the sentence that follows merely restates the previous point with extra ceremony, the trope is doing the work. Cut the trope and the sentence behind it usually goes too.

## More fingerprints (Wikipedia "Signs of AI writing" catalog)

Eight further patterns from the same WikiProject AI Cleanup source, each with stronger empirical support than soft-aesthetic tells. They appear constantly in default LLM prose and almost never in edited human writing.

**Promotional / brochure language.** "nestled," "in the heart of," "boasts a," "vibrant," "breathtaking," "must-visit," "renowned," "stunning," "rich (figurative)," "profound," "groundbreaking." LLMs cannot hold a neutral tone — they drift into travel-brochure voice, especially on places, brands, and "heritage" topics. *"Nestled in the heart of the city, the vibrant district boasts a rich cultural heritage"* → *"The district sits downtown and holds the city's oldest market."* Name the falsifiable fact; delete the adjective.

**Superficial "-ing" analyses.** A present-participle phrase tacked onto a sentence to fake depth: "...symbolizing the community's connection to the land," "...highlighting its importance," "...reflecting broader trends," "...ensuring success." (Distinct from the *comma-linked -ing modifier* tic above — this one is specifically the significance-inflating tail.) The clause adds no information. *"The palette uses blue and gold, symbolizing the region's natural beauty and reflecting a deep connection to place"* → *"The palette uses blue and gold. The architect chose them to reference local bluebonnets."*

**False ranges.** "from X to Y, from A to B" where the endpoints aren't on a real scale. *"Our journey took us from the Big Bang to the cosmic web, from the birth of stars to the dance of dark matter"* → *"The book covers the Big Bang, star formation, and dark matter."* If it's a list, write a list.

**Negative parallelism and tailing negations.** Beyond the hard-banned "Not just X, it's Y": also "Not only X, but also Y" overused, and clipped negation fragments glued to a sentence end — "no guessing," "no wasted motion," "no configuration required." *"The options come from the selected item, no guessing"* → *"The options come from the selected item, so you don't have to guess."* Write the real clause.

**Stacked hedging.** Two or more hedges in one clause: "could potentially possibly be argued," "may perhaps in some cases." One hedge is honest; a stack signals a model covering for uncertainty. *"It could potentially be argued that this might have some effect"* → *"This may affect outcomes"* (or state what you actually found).

**Signposting / announcements.** "Let's dive in," "Let's explore," "Let's break this down," "Here's what you need to know," "Now let's look at," "Without further ado." The model narrates what it's about to do instead of doing it — a tutorial-script tic. (Related to but distinct from podcast-intro voice below, which is the *hook* version: "Picture this," "Imagine a world where.") Cut the meta-line and lead with the content.

**"Whether you're X or Y" audience-spanning.** "Whether you're a first-time founder or a seasoned operator…" — an LLM-favored frame that addresses everyone and commits to no one. Address the specific reader: *"If your first hire is a salesperson…"*

**Mid-paragraph bolded summaries.** "**Key insight:** the data carries the weight." LLMs bold a label mid-paragraph to manufacture emphasis humans rarely use this way. Trust the sentence; delete the label. (Formatting-level emphasis abuse — bold-header-colon lists, mechanical boldface — is covered in `output-formatting.md`.)

**Late-2026 additions (per Wikipedia "Signs of AI writing", checked Dec 2026; the page text says "as of October 2026").** The page lists these among the most common signs:

- **Hedging disclaimers about source availability and recommended usage.** The page tracks this pattern across several model eras. Treat any disclaimer about what sources exist or how the reader should use the text as a tell; either state the fact or cut the sentence (see knowledge-cutoff hedging above).
- **Vague expressions of connection or association.** Instead of stating the relationship between two subjects, the text alludes to it: "in connection with," "connected with," "in association with," "associated with." Name the actual relationship (founded, funded, replaced, cites, contradicts).
- **Undue emphasis on significance, legacy, and broader trends.** The page describes LLM writing as puffing up the importance of its subject: "stands as," "serves as," "is a testament to," "is a reminder," "a key turning point." State what happened and let the reader judge the weight.
- **Vocabulary by model era.** The page lists these word clusters and says the eras are "not hard cutoffs." 2023 to mid-2024 (GPT-4): additionally, boasts, bolstered, crucial, delve, enduring, garner, intricate, interplay, key, landscape, meticulously, pivotal, underscore, tapestry, testament, vibrant. Mid-2024 to mid-2025 (GPT-4o): align with, enhance, fostering, highlighting, showcasing. Mid-2025 to mid-2026 (GPT-5): emphasizing, enhance, highlighting, showcasing. Mid-2026 onward (GPT-6): challenge, clearer, dependable, echoed, foster, leverage, matters, multifaceted, practical, prioritize, quietly, steady, universally. The page notes "delve" dropped off sharply in 2025, so a clean Tier 1 scan is no longer enough; check the newer clusters too, in clusters rather than in isolation.

**"Clean but soulless."** A named failure mode: the text passes the banned-word scan and still has no opinion, no first-hand detail and uniform rhythm. Nothing is flagged, nothing is said. Fix by adding a stance, one detail only the writer would know, and varied sentence length, not by swapping more words.

**Paragraph-opener variety.** If most paragraphs open with the same construction (a topic-sentence definition, a "When X,..." clause, a transition word), recut. Start some paragraphs mid-thought, with a number, a name, or the short answer.

**Expanded filler library.** Cut on sight, in addition to the Tier 2 filler already listed: "in order to" (→ "to"), "due to the fact that" (→ "because"), "at this point in time" (→ "now"), "in the event that" (→ "if"), "has the ability to" (→ "can"), "a myriad of" / "a plethora of" (→ "many"), "pave the way for" (→ "enable"), "shed light on" (→ "explain"), "with respect to" / "in terms of" (→ "for" / "about"), "prior to" / "subsequent to" (→ "before" / "after").

## Pro-human signals to deliberately include

- **Sentence-length variance.** Mix 4-word sentences with 30-word sentences. Burstiness is what humans have and AI doesn't by default.
- **Specific, falsifiable detail.** "Last Tuesday in Pinellas County" beats "recently in Florida." Real names, real places, real dates, real numbers.
- **Opinions and stance.** Take a position. AI hedges; humans commit.
- **First-person and second-person voice.** "I had a client last month who…"; "Your DTI is the deciding factor here."
- **Mild imperfection.** A trailing thought, a parenthetical aside, a "look —" or "honestly."
- **Pop-culture, regional, timely references.** AI cannot generate these convincingly without prompting.
- **Concrete examples over abstractions.** Always.
- **"I don't know"** when relevant. AI never says this; humans do.

## Self-check before delivering

**Run the linter first when you can run code.** Save the draft to a file and run `python3 <skill-dir>/scripts/lint.py <file>`, where `<skill-dir>` is the absolute path of the folder you loaded `SKILL.md` from. The working directory is usually the user's project, so a bare `scripts/lint.py` will not resolve. Pass `-` instead of a file to read stdin, and `--json` for structured output. It counts what a model miscounts by eye: Tier 1 words, em-dashes per 500 words, "Not X, it's Y" formulas, sentence-length spread per paragraph, specifics per 500 words, open placeholders, chatbot artifacts and invisible Unicode. It needs only Python 3.9+.

- **Errors:** fix each one, with two exceptions. Open placeholders (`[NEED: ...]`, `[COMPLIANCE TBD]`, `TK`, `TODO:`) are errors by design so a draft cannot pass as finished; never delete one to get a clean run, list it in the pre-publish TODO. A flagged word inside a quotation, title, proper name or the user's voice sample stays as written; note it and move on.
- **Warnings:** judgment calls. A literal "navigate," a "not X, but Y" that is ordinary negation, a short paragraph flagged for flat cadence. Fix the real ones; leave the rest.
- **Never fix a count by faking it.** A low specifics count is fixed with a real detail from research or a `[NEED: ...]` placeholder, never an invented one. Flat cadence is fixed by rewriting, not by splitting sentences at random.
- **One re-run.** Fix, run once more, stop. Zero warnings is not the goal; warnings you judged fine are reported, not edited away.
- **Voice sample in play:** add `--skip em-dash,burstiness` (the sample overrides those two defaults).
- **Point edits and restores:** lint only the passage you changed (pipe it with `-`). Never act on or report findings in the author's untouched prose. For a point edit, the report is one line at most.
- Report the result (errors and warnings by rule, and any rule skipped and why) in the delivery notes. If the linter could not run, say the self-check was done by hand.

The linter counts points 1 to 5 below. Its specifics count is a proxy (numbers and proper nouns), so a passing count does not prove point 5. Point 6, the adversarial read and the "clean but soulless" check still need a reader.

Run every draft through this six-point audit:

1. Did I use any Tier 1 banned word? (Find/replace.)
2. **Burstiness check.** Does each paragraph contain at least one sentence under 8 words *and* at least one over 25 words? If every sentence sits at 18–24 words, cadence is the AI tell regardless of vocabulary. Per 2026 GPTZero, Turnitin, and Originality.ai documentation, sentence-length variance is the fingerprint that survives longest across prompt rewrites; promoted from a "pro-human signal" to a mandatory check in v0.6.4.
3. More than one em-dash per ~500 words? (Replace the extras with commas, periods or semicolons. This is a reader-perception check, not a detection check.)
4. Any "Not X, but Y" structure? (Rewrite.)
5. At least two pieces of falsifiable detail per 500 words?
6. Any sentence sound like podcast intro voice? (Cut it.)

---

## Why these rules exist (use this when reviewing or explaining a flag)

When the skill flags a draft, **explain the mechanism**, not just the verdict. Readers and writers learn from "this triggers X classifier" — they tune out from "this is bad." The references below are what to cite when a user asks "why is this flagged?"

### Why Tier 1 banned words matter

LLMs over-produce specific words because their training data is biased toward well-edited prose (Wikipedia, news, academic), where words like *delve*, *robust*, *intricate*, *navigate (metaphorical)*, and *unveil* appear at much higher frequency than in casual or first-person human writing. The result: an LLM-written paragraph contains these words at 5–20× the rate of a human-written paragraph on the same topic.

What's the detection mechanism?

- **Perplexity-based detectors** (Originality.ai, GPTZero, Copyleaks) compare each sentence's word probability distribution against an LLM-output baseline. High-frequency LLM words push perplexity *down* into the AI-suspect zone.
- **Reader pattern recognition.** By 2026, *"delve"* and *"tapestry"* are mocked daily on X, Reddit, Bluesky, and Hacker News as proof of GPT authorship. A YMYL brand that emits these words reads as low-trust to both human reviewers and Google's quality raters (the September 2025 Quality Rater Guidelines explicitly call out "rephrased existing content with no original information" as Lowest Quality).
- **Google's helpful content framework (December 2025 "Who, How, Why")** does not penalize AI per se but penalizes *unaccountable, unreviewed, value-free production* — and these words are the most reliable proxy.

### Why em-dash overuse is a model-conditional tell

Em-dash rate varies by model and by release, and it changes between releases, so no claim about which model uses them most stays true for long.

- Training corpora (especially well-edited journalism and books) use em-dashes to vary clause structure. Some models internalize "use em-dashes to sound polished"; vendors have retuned others to suppress them after public mockery of the "ChatGPT hyphen."
- Wikipedia's "Signs of AI writing" now files em-dash overuse under historical indicators: its table of contents lists "Overuse of em dashes (2022–September 2026)" in the "Historical indicators" section (https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing, checked Dec 2026).
- Detector weight is modest. Turnitin's published documentation treats punctuation as a minor contributor; stripping em-dashes from an AI draft moves the score by only a few points. The cost of overuse is mostly *reader perception*, not classifier flags.

Conclusion: the one-per-500-words cap stays as a reader-perception and house-style rule, not as a detection signal. Lead audits with vocabulary, structure and specificity instead. Sources: *Rolling Stone* "ChatGPT hyphen" coverage (2025), Turnitin punctuation-weighting documentation, Wikipedia "Signs of AI writing" (above).

### Why "Not X, but Y" is the strongest structural fingerprint

The rhetorical structure *"It's not just X — it's Y"* (and variants: "It's not about X, it's about Y" / "Not just a tool, but a movement") is the GPT-default rhetorical move when the model needs to elevate a claim. It appears in roughly 3% of LLM output but **less than 0.1% of human-edited prose** (informal corpus comparisons across creator-economy and B2B content, 2024–2026).

Detection: Originality.ai specifically pattern-matches this construction; readers across every major platform call it out. The rule is hard-banned because there is essentially never a good reason to use it in 2026 — there is always a tighter human alternative ("X. And also Y." / direct claim of Y without the false-binary setup).

### Why falsifiable specifics matter

LLMs hallucinate confidently. The mechanism: an LLM predicts the most plausible next token; "in 2024" is more plausible than "on March 14, 2024" because the broader phrase appears more often in training. This produces prose that *sounds* authoritative but lacks the specific, checkable detail a practitioner would naturally include.

Pubcraft's standard — *at least two falsifiable specifics per 500 words* — is calibrated to match the density a credentialed human writer naturally produces. It also serves three functions:

- **E-E-A-T (Experience):** Google's quality raters explicitly look for "first-person operational specifics that only a practitioner would know." Generic prose is rated lower regardless of accuracy.
- **GEO citation:** ChatGPT, Perplexity, and AI Overviews disproportionately cite content with named-source statistics and dated specifics (see `references/geo.md`).
- **Reader trust:** specifics survive skepticism. Generalities don't.

### Why sentence-length variance matters (burstiness)

LLMs default to consistent sentence length because consistent length minimizes prediction loss. Human writing has *bursts* — a 4-word sentence next to a 30-word sentence next to an 8-word sentence. This is "burstiness," and it's the second-strongest perplexity-detector input after vocabulary distribution.

The fix is not to randomly chop sentences. It's to write the way humans actually do: short sentences for emphasis, long sentences for nuance, fragmented sentences when impatient.

### Why "podcast-intro voice" gets cut

Phrases like *"Picture this:"*, *"Imagine a world where..."*, *"In today's fast-paced..."*, and *"Have you ever wondered..."* are the GPT-default opening hooks. They:

- Signal generic content marketing (low-trust).
- Compete with the actual hook (the user's specific situation).
- Are mocked across every platform's AI-tell discourse.

Lead with a specific scenario, number, or contrarian claim instead.

### What to reference when a user asks "why is this bad?"

When flagging, name the mechanism plus the source:

- **Style:** "Originality.ai / GPTZero perplexity scoring," "Reader pattern recognition," "Google's December 2025 'Who, How, Why' framework," "September 2025 Quality Rater Guidelines (page 124+ on AI content)."
- **YMYL:** "September 2025 QRG, trust as dominant E-E-A-T pillar," "March 2026 core update (author-credential pattern; see `seo-article.md`)."
- **GEO:** "Princeton GEO study," "BrightEdge GEO benchmark," "Sedestral 2026 (ChatGPT referrals convert at ~14.2% vs. ~2.8% organic)."
- **Algorithm-specific:** for LinkedIn, the 360Brew classifier; for X, the open-source Grok ranking weights at github.com/xai-org/x-algorithm; for YouTube, the May 21, 2025 mandatory AI disclosure rule and the July 15, 2025 inauthentic-content rule.

Citing the mechanism turns a verdict into a teaching moment. That's the skill's job.
