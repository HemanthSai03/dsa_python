class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def find_min(node):
    while node.left:
        node = node.left
    return node


def delete_node(root, key):

    if root is None:
        return None

    if key < root.value:
        root.left = delete_node(root.left, key)

    elif key > root.value:
        root.right = delete_node(root.right, key)

    else:

        if root.left is None:
            return root.right

        if root.right is None:
            return root.left

        min_node = find_min(root.right)

        root.value = min_node.value

        root.right = delete_node(root.right, min_node.value)

    return root


def inorder(root):

    if root:
        inorder(root.left)
        print(root.value, end=" ")
        inorder(root.right)


# TEST

root = TreeNode(50)
root.left = TreeNode(30)
root.right = TreeNode(70)
root.left.left = TreeNode(20)
root.left.right = TreeNode(40)
root.right.left = TreeNode(60)
root.right.right = TreeNode(80)

print("Before deletion:")
inorder(root)

root = delete_node(root, 50)

print("\nAfter deletion:")
inorder(root)