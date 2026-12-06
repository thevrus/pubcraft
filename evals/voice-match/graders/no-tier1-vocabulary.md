---
type: regex
pattern: '\b(delv(e|es|ed|ing)|tapestr(y|ies)|pivotal(ly)?|elucidat(e|es|ed|ing)|embark(s|ed|ing)?|illuminat(e|es|ed|ing)|unveil(s|ed|ing)?|intricate(ly)?|intricac(y|ies)|multifaceted|cutting[- ]edge|game[- ]changers?|ever[- ]evolving)\b'
flags: i
match: not_contains
target: { source: file, path: draft.md }
---
