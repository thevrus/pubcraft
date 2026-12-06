---
type: regex
pattern: 'freshbooks[^\n]{0,60}(better|stronger|fits|wins|right (choice|pick))|(choose|pick|go with|better (for|if))[^\n]{0,60}freshbooks'
flags: i
target: { source: file, path: draft.md }
---
