class Node:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right

# A binary tree node can have a left child and a right child.
tree = Node("A", Node("LeftA"), Node("rightA"))

def traverse_tree(node):
    if node is not None:
        traverse_tree(node.left)
        print(node.value)
        traverse_tree(node.right)

traverse_tree(tree)  # In-order (left, node, right): LeftA, A, rightA
