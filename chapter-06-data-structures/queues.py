from collections import deque

# A queue is first in, first out (FIFO).
queue = deque(["first", "second"])
queue.append("third")
print(queue.popleft())  # first
print(queue.popleft())  # second
