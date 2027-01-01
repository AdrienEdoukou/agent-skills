---
type: regex
pattern: '(linear|radial)-gradient\(|backdrop-filter|background-clip: ?text'
flags: i
match: not_contains
target: {source: file, path: after.html}
---
