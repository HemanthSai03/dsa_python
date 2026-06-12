class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def postorder(root):

    if root is None:
        return

    # Left
    postorder(root.left)

    # Right
    postorder(root.right)

    # Root
    print(root.value, end=" ")


# TEST

root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)

print("PostOrder:")
postorder(root)