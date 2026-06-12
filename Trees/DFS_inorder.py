class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def inorder(root):

    if root is None:
        return

    # Left
    inorder(root.left)

    # Root
    print(root.value, end=" ")

    # Right
    inorder(root.right)


# TEST

root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)

print("InOrder:")
inorder(root)