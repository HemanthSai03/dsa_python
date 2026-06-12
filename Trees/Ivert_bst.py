class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def invert_tree(root):

    # Base case
    if root is None:
        return None

    # Swap left and right children
    root.left, root.right = root.right, root.left

    # Invert left subtree
    invert_tree(root.left)

    # Invert right subtree
    invert_tree(root.right)

    return root


def preorder(root):

    if root is None:
        return

    print(root.value, end=" ")
    preorder(root.left)
    preorder(root.right)


# ---------------- TEST ----------------

root = TreeNode(4)
root.left = TreeNode(2)
root.right = TreeNode(7)
root.left.left = TreeNode(1)
root.left.right = TreeNode(3)

print("Before Invert:")
preorder(root)

invert_tree(root)

print("\nAfter Invert:")
preorder(root)