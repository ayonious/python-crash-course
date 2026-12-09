class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


# Each node points to the next node in the chain.
first = Node("A")
first.next = Node("B")
first.next.next = Node("C")

current = first
while current is not None:
    print(current.value)  # A, B, C: one per line
    current = current.next
