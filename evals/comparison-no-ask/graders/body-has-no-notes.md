---
type: regex
pattern: 'pubcraft|generated (with|by)|written (with|by) (ai|claude)|\baudit\b|pre-publish|note to (you|the)|score:'
flags: i
match: not_contains
target: { source: file, path: draft.md }
---
