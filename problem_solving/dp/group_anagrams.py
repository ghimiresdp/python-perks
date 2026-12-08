"""
Group Anagrams
--------------

Given a list of strings `strs`, group the anagrams together and return the
groups as a list of lists.

An anagram is a word or phrase formed by rearranging the letters of another
word or phrase, using all the original letters exactly once.

The groups can be returned in any order, and the strings inside each group can
also be in any order.

Example 1:

    Input : strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
    Output: [["bat"], ["nat", "tan"], ["ate", "eat", "tea"]]

    - "eat", "tea" and "ate" are rearrangements of each other.
    - "tan" and "nat" are rearrangements of each other.
    - "bat" has no anagram in the list, so it forms a group on its own.

Example 2:

    Input : strs = [""]
    Output: [[""]]

    An empty string is still a string, and it forms a group by itself.

Example 3:

    Input : strs = ["a"]
    Output: [["a"]]

Constraints:

- 1 <= len(strs) <= 10^4
- 0 <= len(strs[i]) <= 100
- `strs[i]` consists of lowercase English letters.

Follow-up:

This problem builds on "Valid Anagram". Comparing every pair of strings with
an `is_anagram` check takes O(n^2 * k) time, where n is the number of strings
and k is the maximum string length. Can you find a way to put each string into
its group in a single pass over `strs`? What would make two anagrams "look the
same" to a dictionary?

Approach: Hash map with a sorted signature
------------------------------------------

Anagrams contain the same letters, only in a different order. If we remove the
effect of order, every anagram becomes the same value. We call that value the
word's "signature".

Sorting the letters of a word gives such a signature:

    "eat" -> "aet"
    "tea" -> "aet"
    "ate" -> "aet"

Using the signature as a dictionary key, every word goes straight to its group
with a single lookup, so there is no need to compare it with other words.

Step-by-step trace for ["eat", "tea", "tan", "ate", "nat", "bat"]:

------+-----------+---------------------------------------------------------
word  | signature | groups after this step
------+-----------+---------------------------------------------------------
eat   | aet       | {aet: [eat]}
tea   | aet       | {aet: [eat, tea]}
tan   | ant       | {aet: [eat, tea], ant: [tan]}
ate   | aet       | {aet: [eat, tea, ate], ant: [tan]}
nat   | ant       | {aet: [eat, tea, ate], ant: [tan, nat]}
bat   | abt       | {aet: [eat, tea, ate], ant: [tan, nat], abt: [bat]}
------+-----------+---------------------------------------------------------

The values of the dictionary are the groups:
[["eat", "tea", "ate"], ["tan", "nat"], ["bat"]].

Complexity (n = number of strings, k = maximum string length):

- Time : O(n * k log k), each word is sorted once.
- Space: O(n * k), every string is stored in a group, plus one key per group.

Alternative: Character-count signature
--------------------------------------

Anagrams also have the same count of each character, so the counts can be the
signature instead (see `Solution.get_signature`):

    "eat" -> {('e', 1), ('a', 1), ('t', 1)}
    "tea" -> {('t', 1), ('e', 1), ('a', 1)}   (same set)

- A `dict` cannot be a dictionary key because it is mutable, so the
  (character, count) pairs are stored in a `frozenset`, which is immutable,
  hashable, and ignores order.
- Every character appears only once as a key of the count dictionary, so no
  two pairs are equal and the set never loses information.
- Time: O(n * k), building the counts is linear in the length of the word.
- It does not assume lowercase English letters, so it works for any Unicode
  text as well.

Which one is faster in practice?

The count signature has the better time complexity, but the sorted signature
is usually faster here. With k <= 100, `log k` is at most about 7, and
`sorted()` and `str.join()` run in C, while the counting loop runs one Python
bytecode step per character. Big-O describes how the cost grows, but for
small inputs the constant factors decide which one runs faster.
"""


class Solution:
    def get_signature(self, word: str) -> frozenset[tuple[str, int]]:
        """
        Return a signature of `word` that does not depend on letter order.

        Characters are counted in a dictionary, and the (character, count)
        pairs are returned as a `frozenset`, so that all anagrams produce an
        equal, hashable value that can be used as a dictionary key. This is an
        O(k) alternative to sorting the word, where k is its length.

        Args:
            word: The string to compute the signature for.

        Returns:
            A frozenset of (character, count) pairs.

        Example:
            >>> solution = Solution()
            >>> solution.get_signature("tea") == solution.get_signature("eat")
            True
            >>> solution.get_signature("aab") == solution.get_signature("abb")
            False
        """
        signature = {}
        for char in word:
            signature[char] = signature.get(char, 0) + 1
        return frozenset(signature.items())

    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        """
        Group the strings in `strs` that are anagrams of each other.

        Each word is mapped to its signature, its letters in sorted order, and
        added to the group stored under that signature. Anagrams share the
        same signature, so they end up in the same group.

        Args:
            strs: A list of lowercase strings.

        Returns:
            A list of groups, where each group is a list of strings that are
            anagrams of each other. Every string from `strs` appears in exactly
            one group.

        Example:
            >>> strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
            >>> Solution().groupAnagrams(strs)
            [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]
        """
        groups = {}

        for word in strs:
            # To avoid sorted(), use the count-based signature instead:
            # signature = self.get_signature(word)
            signature = "".join(sorted(word))  # "tea" -> "aet"
            groups.setdefault(signature, []).append(word)

        return list(groups.values())


def normalize(groups: list[list[str]]) -> list[list[str]]:
    """
    Sort the strings in each group, then sort the groups, so that two results
    can be compared regardless of the order they were returned in.
    """
    return sorted(sorted(group) for group in groups)


def main():
    solution = Solution()

    assert normalize(
        solution.groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    ) == normalize([["bat"], ["nat", "tan"], ["ate", "eat", "tea"]])
    assert normalize(solution.groupAnagrams([""])) == [[""]]
    assert normalize(solution.groupAnagrams(["a"])) == [["a"]]

    # edge cases
    assert normalize(solution.groupAnagrams(["", ""])) == [["", ""]]  # empties
    assert normalize(solution.groupAnagrams(["abc", "abc"])) == [
        ["abc", "abc"]
    ]  # duplicate strings stay in the same group
    assert normalize(solution.groupAnagrams(["abc", "def", "ghi"])) == [
        ["abc"],
        ["def"],
        ["ghi"],
    ]  # no anagrams at all
    assert normalize(solution.groupAnagrams(["ab", "ba", "abb", "bab"])) == [
        ["ab", "ba"],
        ["abb", "bab"],
    ]  # same letters, different counts
    assert normalize(solution.groupAnagrams(["aab", "abb"])) == [
        ["aab"],
        ["abb"],
    ]  # same set of letters, but not anagrams
    assert normalize(solution.groupAnagrams(["a", "", "a"])) == [
        [""],
        ["a", "a"],
    ]  # empty string mixed with others

    print("All test cases passed!")


if __name__ == "__main__":
    main()
