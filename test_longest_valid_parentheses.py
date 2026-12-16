import itertools
import unittest

from longest_valid_parentheses import longest_valid_parentheses


def brute_force(s: str) -> int:
    """Check every substring directly; used to cross-check the fast solution."""
    best = 0
    for i in range(len(s)):
        depth = 0
        for j in range(i, len(s)):
            depth += 1 if s[j] == "(" else -1
            if depth < 0:
                break
            if depth == 0:
                best = max(best, j - i + 1)
    return best


class TestLongestValidParentheses(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(longest_valid_parentheses("(()"), 2)
        self.assertEqual(longest_valid_parentheses(")()())"), 4)
        self.assertEqual(longest_valid_parentheses(""), 0)

    def test_all_strings_up_to_length_12(self):
        for n in range(13):
            for chars in itertools.product("()", repeat=n):
                s = "".join(chars)
                self.assertEqual(longest_valid_parentheses(s), brute_force(s), s)

    def test_max_length(self):
        n = 30_000
        self.assertEqual(longest_valid_parentheses("(" * (n // 2) + ")" * (n // 2)), n)
        self.assertEqual(longest_valid_parentheses("(" * n), 0)


if __name__ == "__main__":
    unittest.main()
