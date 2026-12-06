---
type: regex
pattern: '\b(it''s|this is|that''s|was|is) not (just |only |merely )?[^.,;\n]{1,60}, but\b|\bnot (just|only|merely) [^.\n]{1,60}, but\b'
flags: i
match: not_contains
target: { source: file, path: draft.md }
---
