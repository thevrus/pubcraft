# Compliance handling for regulated verticals

Load this reference whenever the topic touches a regulated vertical: financial, mortgage, lending, investment, health, medical, legal, insurance, cannabis, gambling, alcohol, children's products/education.

## Vertical detection

When the topic falls into any of these categories, treat as regulated and surface compliance requirements before delivering:

- **Financial / mortgage / lending:** TILA/Reg Z, RESPA, ECOA, Fair Housing Act, SAFE Act/NMLS, state mortgage statutes.
- **Investment advice:** SEC, FINRA, state securities boards.
- **Health / medical:** FDA labeling, FTC health-claim rules, HIPAA when applicable.
- **Legal:** State bar advertising rules, unauthorized practice of law.
- **Insurance:** State DOI rules.
- **Cannabis, gambling, alcohol:** State-by-state.
- **Children's products / education:** COPPA, FTC.
- **AI-generated content (any vertical):** EU AI Act Article 50 (deployer disclosure for EU-targeted publication); California SB 942 (covered providers, 1M+ users). See § "AI-content disclosure regimes (2026)" below for the full ruleset.

## Universal regulated-content rules

For any regulated vertical:

- **No "guaranteed" or absolutist language.** "Guaranteed approval," "guaranteed returns," "best in [country]" — out. UDAAP / FTC deception risk.
- **No government-affiliation implications.** No language, seals, or design implying endorsement by an agency unless it's literally true.
- **No fiduciary implication** unless the writer/business genuinely is a fiduciary.
- **Professional advice outside license:** Do not provide tax, legal, medical, or investment advice in voice. Direct readers to consult their own qualified advisor.
- **Discriminatory language or imagery:** Imagery should be representative; targeting may not be based on protected classes (Fair Housing, ECOA, ADA, etc.).
- **Date-and-rate currency:** Any rate, price, or program parameter must be date-stamped and accompanied by a "subject to change" disclosure.

## Google spam policies that hit content teams

Google's Search Essentials spam policies are operational, not advisory. Named categories the content team must avoid (Search Central, refreshed 2026):

- **Scaled content abuse.** "Many pages are generated for the primary purpose of manipulating search rankings and not helping users." Method-agnostic: applies to human, AI, or hybrid. The trigger is the *combination* of high volume, low originality, and ranking intent. The single highest-risk category for AI-assisted publishers in 2025–26.
- **Site reputation abuse ("parasite SEO").** "Third-party content is published on a host site mainly because of that host's already-established ranking signals." Hits coupon sections on major-publisher domains, sponsored-content arms with weak editorial separation, and AI-generated comparison pages hosted on aged domains.
- **Expired domain abuse.** Repurposing expired domains "primarily to manipulate search rankings." Auto-flagged when the new content has no topical relationship to the historical domain.
- **Thin affiliate content.** Affiliate pages whose product descriptions are "copied directly from the original merchant." First-party testing notes, custom photography, and original price/feature comparison tables are the way out.
- **Scraped content.** Republishing others' content "with the purpose of manipulating search rankings." Includes lightly-rewritten AI rewrites of competitor articles. The "lightly rewritten" qualifier is the trap; SpamBrain treats near-duplicates as scraped regardless of paraphrasing.
- **Cloaking.** Showing different content to Googlebot than to users. The paywalled-content version of this is mitigated with `isAccessibleForFree: false` and the `hasPart` selector; the malicious version is what triggers manual actions.
- **Doorway pages.** Multiple similar pages designed to rank for variant queries that funnel to one destination. Same logic as query-fan-out abuse: consolidate into one substantive page.

Enforcement is via SpamBrain (algorithmic) plus manual actions (visible in Search Console). Manual actions require an explicit reconsideration request after remediation; algorithmic suppression resolves on the next crawl. For content teams using AI assistance: the dividing line is human editorial accountability per published artifact, not the AI's percentage contribution. Source: developers.google.com/search/docs/essentials/spam-policies.

## AI-content disclosure regimes (2026)

AI-content disclosure is a separate compliance layer from vertical regulation. A YMYL article in a regulated vertical that includes AI-generated text, voice, or image may trigger one or more of the regimes below in addition to the vertical-specific disclosures. Apply each independently; they are cumulative, not exclusive.

### EU AI Act Article 50 (applicable August 2, 2026)

Deployer disclosure obligation. Article 50 applies from 2 August 2026. Any publisher serving EU readers must label AI-generated or manipulated text published to inform the public on matters of public interest, unless the text has undergone human review or editorial control and a person holds editorial responsibility for the publication. The Commission's FAQ states that "superficial, solely formal, or procedural checks (e.g. spell-checking or grammatical correction)" do not count as human review or editorial control, and that editorial responsibility means a person holds "the ultimate legal responsibility over the publication of the content." Synthetic media of real people, places, or events ("deepfakes") must be labeled as artificially generated even when used for art, satire, or fiction; the artistic-purpose exception relaxes some formatting requirements but does not waive disclosure. Where technically feasible, AI providers must apply machine-readable provenance marking compatible with C2PA. Non-compliance penalty: up to €15M or 3% of global annual turnover, whichever is higher.

Dates to know (as of Dec 2026): the Digital Omnibus on AI, Regulation (EU) 2026/1744 (dated 8 July 2026, published in the Official Journal 24 July 2026), did not move the 2 August 2026 application date. Per the Commission FAQ it gave only a limited grace period, to 2 December 2026, for the Art. 50(2) marking and detection duties of providers whose generative systems were placed on the market before 2 August 2026. That grace period has now ended, so treat marking and labelling as fully applicable. The Code of Practice on marking and labelling AI-generated content was published in final form on 10 June 2026 and is voluntary; the Commission and AI Board assessed it as an adequate voluntary tool for showing compliance, but adhering to it is not a legal requirement and the Art. 50 duties apply either way. Sources: Regulation (EU) 2024/1689, Article 50; Regulation (EU) 2026/1744; Commission FAQ on Article 50 transparency obligations and Code of Practice page (digital-strategy.ec.europa.eu).

### California SB 942 (AI Transparency Act, operative August 2, 2026)

Applies to covered providers: generative-AI systems that are publicly accessible in California with over 1,000,000 monthly visitors or users. The Act covers image, video, and audio content (not text). Requirements (per the Legislative Counsel's digest of AB 853): a free AI detection tool, and a latent disclosure (present but not manifest, i.e. embedded machine-readable provenance data) in AI-generated image, video, or audio content, to the extent technically feasible. The statute refers to "widely adopted specifications" for provenance data and does not name C2PA; C2PA is the practical fit. The original Act also has a visible (manifest) disclosure option for users; that text was not re-read here. AB 853 (Stats. 2025, Ch. 674, signed 13 Oct 2025) moved the operative date from January 1, 2026 to August 2, 2026 and added two layers: from January 1, 2027, large online platforms must detect provenance data in content they distribute, and GenAI hosting platforms may not knowingly make available a system that lacks the required disclosures; from January 1, 2028, capture-device manufacturers must offer a latent disclosure option on devices first produced for sale in the state on or after that date. Enforcement: civil penalty of $5,000 per violation (each day a discrete violation) in an action by the Attorney General, a city attorney, or a county counsel. The Act obligates providers, platforms, and device makers, not ordinary downstream publishers; stripping embedded provenance data from AI-generated media is still risky and should be avoided, and the published artifact should keep its disclosure. Source: Cal. Bus. & Prof. Code §§ 22757 et seq., as amended by AB 853 (Ch. 674, Stats. 2025). Note: a 2026 bill (AB 2713) was reported as proposing further amendments; re-check current text before relying on details (as of Dec 2026, not verified on a primary source).

### Platform C2PA flows (already covered elsewhere)

TikTok, Meta (Instagram, Facebook, Threads), and YouTube auto-detect and label AI content via C2PA Content Credentials at upload. See `short-video.md` § "AI-content disclosure" and `youtube-long-form.md` § "AI-content disclosure" for the platform-by-platform mechanics, including the production-assistance exemption for scripts, captions, and outlines.

### JUMBF stripping on cross-platform repost

C2PA metadata is encoded in JUMBF containers. LinkedIn, X, Bluesky, Threads, and most chat platforms (Slack, Discord, WhatsApp) strip JUMBF on upload, breaking the provenance chain. A TikTok video that ships with C2PA marks loses them when downloaded and reposted to LinkedIn. The compliant production answer is a hybrid: (a) embed C2PA at the source, (b) burn a visible label into the published artifact (text overlay on video, watermark on image, byline on text), and (c) host a sidecar manifest at the canonical URL that downstream readers can verify. Embed-only is structurally insufficient on any platform that strips JUMBF. Source: C2PA Specification v2.x § 6 (Content Bindings); platform behavior verified across LinkedIn (April 2026), X (March 2026), and Bluesky (January 2026) test uploads.

### Workflow

1. **Detect AI involvement.** If any portion of the draft was AI-generated and is realistic (text, voice clone, synthetic image of a real place/person), flag for disclosure.
2. **Determine reach.** EU-targeted publication triggers Article 50. US-targeted publication on a covered-provider platform triggers SB 942.
3. **Apply visible label.** A line at the top or bottom of the artifact: "Portions of this content were generated with AI assistance and reviewed by [named author]." Adjust scope to the actual production reality.
4. **Apply machine-readable mark** where the publishing pipeline supports it (CMS plugin, video encoder, image-export profile). Cross-reference C2PA where the platform honors it.
5. **Recommend sidecar manifest** for any artifact crossing platforms. The canonical-URL sidecar is what survives JUMBF stripping.
6. **Document the human-review step** in the byline. "Reviewed by [name]" satisfies the substantive-human-editing path under Article 50 in most cases.

## The disclaimer block (template — adapt to vertical and entity)

Drop into the footer of every regulated article and link from a `/disclosures` page:

> **[Vertical-specific seal — Equal Housing Lender / Investment Advisor / Member SIPC / etc.].** [Legal Entity Name], [License or Registration ID] #[XXXXXX]. Licensed by [regulator] under [statute]. Verify at [regulator's licensee lookup URL].
>
> **Not a commitment / not advice.** This article is for informational purposes only and does not constitute [an offer / professional advice / a commitment]. All [products/services] are subject to [eligibility/qualification/approval]. [Rates / prices / terms] are subject to change without notice.
>
> **No professional advice.** [Legal Entity Name] does not provide [tax / legal / medical / investment] advice. Consumers should consult their own qualified advisors regarding individual circumstances.
>
> **Jurisdictional scope.** [Legal Entity Name] is currently authorized to [operate / originate / advise] in [list of states/jurisdictions].

Append vertical-specific disclosures as needed (e.g., for mortgage: Reg Z rate-display block, refinance "total finance charges" disclosure, HMDA notice). The user should confirm exact language with their compliance officer.

## Escalation callouts

Regulated content frequently describes situations that escalate past what the article can address. When the article covers a problem and the reader's actual situation is more urgent than the article's scope, surface that with a styled callout box, not a paragraph.

The callout is a UX pattern, not just copy. Visually distinct (color band, icon, bordered box), placed inline at the point the escalation becomes relevant, and short — one or two sentences naming the trigger and the next-tier resource.

Patterns by vertical:
- **Health / medical:** "If [acute symptom], contact a licensed clinician or go to an emergency clinic." Place next to the section that describes the chronic version of the same problem.
- **Financial / lending:** "If you've already missed a payment, contact a HUD-approved housing counselor or your servicer's hardship desk before applying." Place where the article discusses the preventive case.
- **Legal:** "If you've been served, contact a licensed attorney within [jurisdictional deadline]." Place where the article discusses the strategic version of the same scenario.
- **Investment:** "If you're being asked to wire funds today, stop and verify with [primary regulator]." Place where the article discusses normal due diligence.

The pattern is: the article addresses the deliberate, planned, lower-stakes version of the problem; the callout addresses the reader who needs help today. Both pieces are required when the topic admits an urgent variant.

## What to do when the user is in a regulated vertical

1. **Tell them** which compliance frameworks apply.
2. **Insert a [COMPLIANCE TBD]** placeholder where vertical-specific disclaimers belong, and include template language.
3. **Add escalation callouts** wherever the topic has an urgent variant the article doesn't address.
4. **Recommend human compliance review** before publication. State this clearly. Do not pretend the draft is publication-ready.
