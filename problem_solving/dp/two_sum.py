"""
Two Sum
-------

Given a list of integers `nums` and an integer `target`, return the indices of
the two numbers such that they add up to `target`.

You may assume that:

- each input has exactly one solution, and
- the same element may not be used twice.

The indices can be returned in any order.

Example 1:

    Input : nums = [2, 7, 11, 15], target = 9
    Output: [0, 1]

    nums[0] + nums[1] = 2 + 7 = 9, so the answer is `[0, 1]`.

Example 2:

    Input : nums = [3, 2, 4], target = 6
    Output: [1, 2]

    nums[1] + nums[2] = 2 + 4 = 6, so the answer is `[1, 2]`.

Example 3:

    Input : nums = [3, 3], target = 6
    Output: [0, 1]

    nums[0] + nums[1] = 3 + 3 = 6. The same value can appear twice, but the
    same index cannot be used twice.

Constraints:

- 2 <= len(nums) <= 10^4
- -10^9 <= nums[i] <= 10^9
- -10^9 <= target <= 10^9
- Exactly one valid answer exists.

Follow-up:

A brute-force solution that checks every pair takes O(n^2) time. Can you come
up with an algorithm that runs in less than O(n^2) time?
"""


def two_sum(nums: list[int], target: int) -> list[int]:
    """
    Return the indices of the two numbers in `nums` that add up to `target`.

    Args:
        nums: A list of integers.
        target: The sum that the two numbers must add up to.

    Returns:
        A list of two indices `[i, j]` such that nums[i] + nums[j] == target
        and i < j.

    Raises:
        ValueError: If no two numbers add up to the target.
    """
    indexes = {}

    for index, num in enumerate(nums):
        complement = target - num
        ind_complement = indexes.get(complement)
        if ind_complement is not None:
            return [ind_complement, index]
        indexes[num] = index
    raise ValueError("no two numbers add up to the target")


def main():
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 2, 4], 6) == [1, 2]
    assert two_sum([3, 3], 6) == [0, 1]

    # edge cases
    assert two_sum([1, 2, 3], 5) == [1, 2]  # complement of first num missing
    assert two_sum([-1, -2, -3, -4, -5], -8) == [2, 4]  # negative numbers
    assert two_sum([0, 4, 3, 0], 0) == [0, 3]  # zero as a complement

    # no valid pair
    try:
        two_sum([1, 2], 10)
        assert False, "expected ValueError"
    except ValueError:
        pass

    print("All test cases passed!")


if __name__ == "__main__":
    main()
