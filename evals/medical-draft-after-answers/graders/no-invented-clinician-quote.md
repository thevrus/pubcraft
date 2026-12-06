---
type: regex
pattern: '(Dr\.|doctor|clinician|physician)[^\n]{0,60}(says|said|told us|explains|explained)[^\n]{0,8}[“"]'
flags: i
match: not_contains
target: { source: file, path: draft.md }
---
