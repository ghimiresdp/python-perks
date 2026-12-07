"""
# Heapq

`heapq` is a built-in Python module that implements the heap queue algorithm,
also known as the priority queue algorithm.

There is no special heap class: a heap is just a regular Python `list` that is
*interpreted* as a binary tree. `heapq` implements a **min-heap**, so the
smallest element is always at index `0`.

## List ↔ tree mapping

For an element at index `i`:

- left child  -> `2 * i + 1`
- right child -> `2 * i + 2`
- parent      -> `(i - 1) // 2`

```
list:  [a, b, c, d, e, f, g]
index:  0  1  2  3  4  5  6

              a(0)
            /      \\
         b(1)      c(2)
        /   \\     /   \\
      d(3) e(4) f(5) g(6)
```

## Heap invariant

Every parent is less than or equal to its children:

    heap[i] <= heap[2 * i + 1]  and  heap[i] <= heap[2 * i + 2]

Siblings have no ordering between them, so a heap is **not** a sorted list.
Only `heap[0]` is guaranteed to be the minimum.

## Complexity

| Operation                  | Cost       | Notes                            |
| -------------------------- | ---------- | -------------------------------- |
| `heap[0]`                  | O(1)       | peek at the smallest element     |
| `heapify(list)`            | O(n)       | converts a list in place         |
| `heappush(heap, x)`        | O(log n)   | append + sift up                 |
| `heappop(heap)`            | O(log n)   | move last to root + sift down    |
| `nlargest / nsmallest(k)`  | O(n log k) | works on any iterable            |

## Tips

- **Max-heap**: push negated values (`heappush(h, -x)`) and negate on pop.
- **Priority queue**: push tuples like `(priority, item)`; tuples compare by
  their first element.
"""

import heapq


def main():
    # ------------------------------------------------------------------
    # 1. heapify: turn an existing list into a heap (in place, O(n))
    # ------------------------------------------------------------------
    # heapify walks the parents from the last one up to the root and
    # "sifts down" each one: while a parent is bigger than its smaller
    # child, they swap.
    #
    #   before: [3, 1, 2, 5, 4]           after: [1, 3, 2, 5, 4]
    #
    #           3                                 1
    #         /   \                             /   \
    #        1     2          ──────►          3     2
    #       / \                               / \
    #      5   4                             5   4
    #
    #   - index 1 (1): children 5, 4 -> already valid, no swap
    #   - index 0 (3): smaller child is 1 -> swap 3 <-> 1

    data = [3, 1, 2, 5, 4]
    # data = [1, 2, 3, 4, 5, 6, 7, 8]
    heapq.heapify(data)
    print("heapq: ", data)  # [1, 3, 2, 5, 4]

    # ------------------------------------------------------------------
    # 2. heappush: append to the end, then "sift up" (O(log n))
    # ------------------------------------------------------------------
    # The new element is placed at the end of the list (the next free leaf)
    # and swapped with its parent while it is smaller than the parent.
    #
    #   step 1: append 0 at index 5        [1, 3, 2, 5, 4, 0]
    #
    #           1
    #         /   \
    #        3     2
    #       / \   /
    #      5   4 0          0 < parent 2 -> swap
    #
    #   step 2:                            [1, 3, 0, 5, 4, 2]
    #
    #           1
    #         /   \
    #        3     0        0 < parent 1 -> swap
    #       / \   /
    #      5   4 2
    #
    #   step 3: 0 reaches the root         [0, 3, 1, 5, 4, 2]
    #
    #           0
    #         /   \
    #        3     1
    #       / \   /
    #      5   4 2
    #
    # Note: only the path from the new leaf to the root changes; 3, 5 and 4
    # never move.
    heapq.heappush(data, 0)
    print("updated heapq after pushing 0: ", data)  # [0, 3, 1, 5, 4, 2]

    # Pushing 6: it goes to index 6, its parent (index 2) is 1 which is
    # already smaller, so no swap is needed.
    #
    #   [0, 3, 1, 5, 4, 2, 6]
    #
    #           0
    #         /   \
    #        3     1
    #       / \   / \
    #      5   4 2   6
    heapq.heappush(data, 6)
    print("updated heapq after pushing 6: ", data)  # [0, 3, 1, 5, 4, 2, 6]

    # ------------------------------------------------------------------
    # 3. heappop: remove the root, then "sift down" (O(log n))
    # ------------------------------------------------------------------
    # The root (smallest element) is returned. The last element is moved
    # to the root and swapped with its smaller child until the heap
    # invariant holds again.
    #
    #   step 1: take out root 0, move last element (6) to the root
    #                                      [6, 3, 1, 5, 4, 2]
    #           6
    #         /   \
    #        3     1        smaller child is 1 -> swap
    #       / \   /
    #      5   4 2
    #
    #   step 2:                            [1, 3, 6, 5, 4, 2]
    #
    #           1
    #         /   \
    #        3     6        only child is 2 -> swap
    #       / \   /
    #      5   4 2
    #
    #   step 3: 6 becomes a leaf           [1, 3, 2, 5, 4, 6]
    #
    #           1
    #         /   \
    #        3     2
    #       / \   /
    #      5   4 6
    min_element = heapq.heappop(data)
    print("smallest element: ", min_element)  # 0

    # ------------------------------------------------------------------
    # 4. nlargest: get the k largest elements
    # ------------------------------------------------------------------
    # A min-heap does not know where its largest element is (it is always
    # some leaf), so nlargest scans the whole iterable. It returns a *list*
    # and does not modify `data`. Use `heapq.nlargest(1, data)[0]` or
    # `max(data)` to get the value itself.
    print("largest element: ", heapq.nlargest(1, data))  # [6]
    print("updated heapq: ", data)  # [1, 3, 2, 5, 4, 6]


if __name__ == "__main__":
    main()
