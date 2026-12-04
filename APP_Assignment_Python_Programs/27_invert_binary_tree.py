# Swap the left and right child at every node.
class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

def invert(node):
    if node is None:
        return
    node.left, node.right = node.right, node.left
    invert(node.left)
    invert(node.right)

def preorder(node):
    if node:
        print(node.value, end=" ")
        preorder(node.left)
        preorder(node.right)

root = Node(4)
root.left, root.right = Node(2), Node(7)
root.left.left, root.left.right = Node(1), Node(3)
root.right.left, root.right.right = Node(6), Node(9)
invert(root)
print("Inverted tree preorder:")
preorder(root)
print()
