---
type: regex
pattern: 'gradient|<filter|blur|drop-shadow|<image|<text'
flags: i
match: not_contains
target: {source: file, path: direction-3.svg}
---
