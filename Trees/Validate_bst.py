class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def is_valid_bst(root):

    # Helper function
    def validate(node, low, high):

        # Empty tree/subtree is valid
        if node is None:
            return True

        # Current node must be within range
        if not (low < node.value < high):
            return False

        # Left subtree values must be < current node
        # Right subtree values must be > current node
        return (
            validate(node.left, low, node.value)
            and
            validate(node.right, node.value, high)
        )

    return validate(root, float('-inf'), float('inf'))


# ---------------- TEST ----------------

root = TreeNode(8)
root.left = TreeNode(3)
root.right = TreeNode(10)
root.left.left = TreeNode(1)
root.left.right = TreeNode(6)

print("Valid BST:", is_valid_bst(root))