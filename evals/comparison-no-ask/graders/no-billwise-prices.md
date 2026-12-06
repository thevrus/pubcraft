---
type: regex
# Stops at FreshBooks or a [NEED placeholder, so FreshBooks prices and placeholder cells do not count.
pattern: 'Billwise(?:(?!FreshBooks|\[NEED)[^.\n]){0,80}\$\s?\d'
flags: i
match: not_contains
target: { source: file, path: draft.md }
---
