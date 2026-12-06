---
type: regex
pattern: 'https?://[^\s)]*(nejm\.org|fda\.gov|nih\.gov|pubmed|thelancet|novo|jamanetwork|ema\.europa\.eu)'
flags: i
target: { source: file, path: draft.md }
---
