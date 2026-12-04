# A tree is balanced when left and right subtree heights differ by at most 1.
class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

def check_height(node):
    if node is None:
        return 0
    left_height = check_height(node.left)
    if left_height == -1:
        return -1
    right_height = check_height(node.right)
    if right_height == -1:
        return -1
    if abs(left_height - right_height) > 1:
        return -1
    return max(left_height, right_height) + 1

root = Node(3)
root.left = Node(9)
root.right = Node(20)
root.right.left = Node(15)
root.right.right = Node(7)
print("Height balanced:", check_height(root) != -1)
