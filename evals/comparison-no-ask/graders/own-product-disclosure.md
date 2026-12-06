---
type: regex
pattern: '^[\s\S]{0,1800}?(disclos|our own (product|app)|we (make|build|built|are the (makers|team))|our (product|app))'
flags: i
target: { source: file, path: draft.md }
---
