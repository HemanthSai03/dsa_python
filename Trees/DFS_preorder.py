class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def preorder(root):

    if root is None:
        return

    # Visit Root
    print(root.value, end=" ")

    # Visit Left
    preorder(root.left)

    # Visit Right
    preorder(root.right)


# TEST

root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)

print("PreOrder:")
preorder(root)