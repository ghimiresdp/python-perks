"""
Valid Anagram
-------------

Given two strings `s` and `t`, return `True` if `t` is an anagram of `s`, and
`False` otherwise.

An anagram is a word or phrase formed by rearranging the letters of another
word or phrase, using all the original letters exactly once.

Example 1:

    Input : s = "anagram", t = "nagaram"
    Output: True

    Both strings contain a x3, n x1, g x1, r x1, m x1, so `t` is a
    rearrangement of `s`.

Example 2:

    Input : s = "rat", t = "car"
    Output: False

    `s` contains "t" but `t` does not, and `t` contains "c" but `s` does not.

Example 3:

    Input : s = "aacc", t = "ccac"
    Output: False

    Both strings use the same set of letters {a, c}, but the counts differ:
    `s` has a x2, c x2 while `t` has a x1, c x3.

Constraints:

- 1 <= len(s), len(t) <= 5 * 10^4
- `s` and `t` consist of lowercase English letters.

Follow-up:

Sorting both strings and comparing them takes O(n log n) time. Can you come up
with an algorithm that runs in O(n) time? What if the inputs contain Unicode
characters? How would you adapt your solution in such a case?
"""


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        """
        Return whether `t` is an anagram of `s`.

        Args:
            s: The original string.
            t: The string to check against `s`.

        Returns:
            True if `t` uses exactly the same characters as `s` with the same
            counts, False otherwise.
        """
        if len(s) != len(t):
            return False
        key_map = {}
        for char1, char2 in zip(s, t):
            key_map[char1] = key_map.get(char1, 0) + 1
            key_map[char2] = key_map.get(char2, 0) - 1
        return not any(key_map.values())


def main():
    solution = Solution()

    assert solution.isAnagram("anagram", "nagaram") is True
    assert solution.isAnagram("rat", "car") is False
    assert solution.isAnagram("aacc", "ccac") is False

    # edge cases
    assert solution.isAnagram("a", "a") is True  # single character
    assert solution.isAnagram("a", "b") is False  # single, different character
    assert solution.isAnagram("ab", "a") is False  # different lengths
    assert solution.isAnagram("abc", "abcc") is False  # extra repeated char
    assert solution.isAnagram("listen", "silent") is True
    assert solution.isAnagram("aaaa", "aaaa") is True  # identical strings
    assert solution.isAnagram("abcd", "dcba") is True  # fully reversed

    # Unicode (follow-up)
    assert solution.isAnagram("日本語", "語本日") is True
    assert solution.isAnagram("café", "éfac") is True

    print("All test cases passed!")


if __name__ == "__main__":
    main()
