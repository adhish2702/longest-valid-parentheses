"""Length of the longest valid (well-formed) parentheses substring."""


def longest_valid_parentheses(s: str) -> int:
    """Return the length of the longest well-formed parentheses substring of s.

    The stack holds indices of unmatched characters. Its bottom element is the
    index just before the current candidate substring, so after each match the
    valid length ending at i is i - stack[-1].

    Time: O(n), Space: O(n)
    """
    stack = [-1]
    best = 0
    for i, ch in enumerate(s):
        if ch == "(":
            stack.append(i)
        else:
            stack.pop()
            if stack:
                best = max(best, i - stack[-1])
            else:
                stack.append(i)  # unmatched ')': new boundary
    return best


if __name__ == "__main__":
    print(longest_valid_parentheses(input("Enter parentheses string: ").strip()))
