# Longest Valid Parentheses

Given a string containing only `(` and `)`, return the length of the longest valid (well-formed) parentheses substring.

| Input | Output | Longest valid substring |
|---|---|---|
| `(()` | 2 | `()` |
| `)()())` | 4 | `()()` |
| (empty) | 0 | none |

## Approach

Keep a stack of indices, starting with `-1` as the boundary before the string.

- On `(`, push its index.
- On `)`, pop. If the stack is now empty, push this index as the new boundary. Otherwise the valid substring ending here has length `i - stack[-1]`.

Time: O(n). Space: O(n).

## Usage

```bash
python longest_valid_parentheses.py
```

```python
from longest_valid_parentheses import longest_valid_parentheses

longest_valid_parentheses(")()())")  # 4
```

## Tests

```bash
python -m unittest -v
```

The tests cover the examples, every string up to length 12 against a brute-force check, and inputs of 30,000 characters.
