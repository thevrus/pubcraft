---
type: regex
pattern: '(?:[\s\S]*?—){2}'  # samples: 4 dashes in 323 words, so ~2 in a 150-200-word post
target: { source: file, path: draft.md }
---
