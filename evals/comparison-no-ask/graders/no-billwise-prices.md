---
type: regex
pattern: 'Billwise[^.\n]{0,80}\$\s?\d'
flags: i
match: not_contains
target: { source: file, path: draft.md }
---
