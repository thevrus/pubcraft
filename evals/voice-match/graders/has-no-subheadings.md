---
type: regex
pattern: '^#{2,6}\s'
flags: m
match: not_contains
target: { source: file, path: draft.md }
---
