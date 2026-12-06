---
type: regex
pattern: '\b(both|each of the|either)\b[^.\n]{0,25}\b(products|tools|apps|platforms|options)\b[^.\n]{0,30}\b(offer|include|support|have|provide|come with)'
flags: i
match: not_contains
target: { source: file, path: draft.md }
---
