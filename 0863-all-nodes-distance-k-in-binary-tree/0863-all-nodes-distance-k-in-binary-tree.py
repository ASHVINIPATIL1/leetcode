# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

from collections import deque

class Solution:
    def __init__(self):
        self.parent = {}

    def addParent(self, root):
        if not root:
            return

        if root.left:
            self.parent[root.left] = root

        self.addParent(root.left)

        if root.right:
            self.parent[root.right] = root

        self.addParent(root.right)

    def collectKDistanceNodes(self, target, k, result):

        que = deque([target])

        visited = set()
        visited.add(target.val)

        while que:

            n = len(que)

            if k == 0:
                break

            for _ in range(n):

                curr = que.popleft()

                if curr.left and curr.left.val not in visited:
                    que.append(curr.left)
                    visited.add(curr.left.val)

                if curr.right and curr.right.val not in visited:
                    que.append(curr.right)
                    visited.add(curr.right.val)

                if curr in self.parent and self.parent[curr].val not in visited:
                    que.append(self.parent[curr])
                    visited.add(self.parent[curr].val)

            k -= 1

        while que:
            temp = que.popleft()
            result.append(temp.val)

    def distanceK(self, root, target, k):

        result = []

        self.addParent(root)

        self.collectKDistanceNodes(target, k, result)

        return result