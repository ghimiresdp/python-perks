from collections import deque

if __name__ == "__main__":
    # create a deque object
    dq = deque()

    # add elements to the right end of the deque
    dq.append(1)  # deque([1])
    dq.append(2)  # deque([1, 2])
    print(dq)

    # add elements to the left end of the deque
    dq.appendleft(3)  # deque([3, 1, 2])
    dq.appendleft(4)  # deque([4, 3, 1, 2])
    print(dq)

    # pop element from the right end of the deque
    dq.pop()  # deque([4, 3, 1])
    print(dq)

    # pop element from the left end of the deque
    dq.popleft()  # deque([3, 1])
    print(dq)

    # get the length of the deque
    print(f"Length of deque: {len(dq)}")  # Length of deque

    # clear the deque
    dq.clear()  # deque([])
    print(dq)

    # rotate the deque to the right by 1
    dq = deque([1, 2, 3, 4])
    dq.rotate(1)  # deque([4, 1, 2, 3])
    print(dq)

    # rotate the deque to the left by 2
    dq.rotate(-2)  # deque([2, 3, 4, 1])
    print(dq)
