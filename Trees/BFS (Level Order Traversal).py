from collections import deque


class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def bfs(root):

    if root is None:
        return

    # Queue stores nodes to visit
    queue = deque([root])

    while queue:

        # Remove first node
        current = queue.popleft()

        print(current.value, end=" ")

        # Add left child
        if current.left:
            queue.append(current.left)

        # Add right child
        if current.right:
            queue.append(current.right)


# TEST

root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(4)
root.left.right = TreeNode(5)

print("BFS:")
bfs(root)