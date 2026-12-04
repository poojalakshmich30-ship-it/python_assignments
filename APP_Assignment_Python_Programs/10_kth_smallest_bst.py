# Inorder traversal of a BST visits values from smallest to largest.
class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

def inorder(node, values):
    if node is not None:
        inorder(node.left, values)
        values.append(node.value)
        inorder(node.right, values)

root = Node(8)
root.left = Node(3)
root.right = Node(10)
root.left.left = Node(1)
root.left.right = Node(6)
root.left.right.left = Node(4)
root.left.right.right = Node(7)
root.right.right = Node(14)
root.right.right.left = Node(13)

k = int(input("Enter k: "))
values = []
inorder(root, values)
if 1 <= k <= len(values):
    print("Kth smallest:", values[k - 1])
else:
    print("Invalid k")
