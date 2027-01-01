---
type: regex
pattern: 'gradient|<filter|blur|drop-shadow'
flags: i
match: not_contains
target: {source: file, path: poster.svg}
---
