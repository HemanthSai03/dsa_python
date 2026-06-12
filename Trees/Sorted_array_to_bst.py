class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def sorted_array_to_bst(nums):

    def build(left, right):

        # No elements left
        if left > right:
            return None

        # Middle element becomes root
        mid = (left + right) // 2

        root = TreeNode(nums[mid])

        # Build left subtree
        root.left = build(left, mid - 1)

        # Build right subtree
        root.right = build(mid + 1, right)

        return root

    return build(0, len(nums) - 1)


def preorder(root):

    if root is None:
        return

    print(root.value, end=" ")
    preorder(root.left)
    preorder(root.right)


# ---------------- TEST ----------------

nums = [-10, -3, 0, 5, 9]

root = sorted_array_to_bst(nums)

print("Preorder Traversal:")
preorder(root)