"""
Single Number
-------------

Given a non-empty list of integers in which every element appears exactly twice
except for one element that appears only once, find that single element.

The solution should run in linear time, O(n), and use only constant extra
space, O(1).

Example:

    Input : [4, 1, 2, 1, 2]
    Output: 4

    1 and 2 appear twice, while 4 appears only once, so the answer is `4`.

Approach: Bitwise XOR (^)
-------------------------

A simple solution is to count occurrences with a dictionary, but that needs
O(n) extra space. Instead, we use three properties of the XOR operator:

1. a ^ 0 = a            (XOR with zero leaves a number unchanged)
2. a ^ a = 0            (XOR of a number with itself cancels out)
3. a ^ b = b ^ a        (XOR is commutative and associative, so the order
   (a ^ b) ^ c          in which numbers are combined does not matter)
       = a ^ (b ^ c)

Because of property 3, XOR-ing every number in the list is equivalent to
grouping identical numbers together:

    4 ^ 1 ^ 2 ^ 1 ^ 2  =  4 ^ (1 ^ 1) ^ (2 ^ 2)
                       =  4 ^   0     ^   0       (property 2)
                       =  4                       (property 1)

Every duplicated pair cancels itself to 0, leaving only the single number.

Step-by-step trace for [4, 1, 2, 1, 2] (starting with single_num = 0):

--------+-----------------------+---------------+------------------------------
num     | single_num ^ num      | binary        | Remarks
--------+-----------------------+---------------+------------------------------
-       | 0                     | 000           | initial value
4       | 0 ^ 4 = 4             | 000 ^ 100=100 | 4 is added
1       | 4 ^ 1 = 5             | 100 ^ 001=101 | 1 is added
2       | 5 ^ 2 = 7             | 101 ^ 010=111 | 2 is added
1       | 7 ^ 1 = 6             | 111 ^ 001=110 | 1 cancels out
2       | 6 ^ 2 = 4             | 110 ^ 010=100 | 2 cancels out
--------+-----------------------+---------------+------------------------------

The final value is 4, which is the single number.

Complexity:

- Time : O(n), each element is visited exactly once.
- Space: O(1), only a single integer accumulator is used.
"""


def single_number(nums: list[int]) -> int:
    """
    Return the element that appears only once in `nums`.

    Every other element in `nums` must appear exactly twice. All values are
    XOR-ed together so that duplicated pairs cancel each other out (x ^ x = 0),
    leaving only the unique element (0 ^ x = x).

    Args:
        nums: A non-empty list of integers where every element appears twice
            except for one.

    Returns:
        The integer that appears exactly once.

    Example:
        >>> single_number([4, 1, 2, 1, 2])
        4
        >>> single_number([2, 2, 1])
        1
        >>> single_number([7])
        7
    """
    single_num = 0
    for num in nums:
        single_num ^= num  # pairs cancel out, the single number remains
    return single_num


def main():
    list1: list = [4, 1, 2, 1, 2]
    print(single_number(list1))  # 4

    list2: list = [1, 2, 3, 4, 5, 6, 7, 8, 1, 2, 3, 4, 5, 6, 7]
    print(single_number(list2))  # 8


if __name__ == "__main__":
    main()
