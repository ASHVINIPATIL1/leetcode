# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque

class Solution:
    def verticalTraversal(self, root):
        if not root:
            return []

        q = deque([(root, 0, 0)])
        nodes = []

        while q:
            node, row, col = q.popleft()

            nodes.append((col, row, node.val))

            if node.left:
                q.append((node.left, row + 1, col - 1))

            if node.right:
                q.append((node.right, row + 1, col + 1))

        nodes.sort()

        result = []
        prev_col = float('-inf')

        for col, row, val in nodes:
            if col != prev_col:
                result.append([])
                prev_col = col

            result[-1].append(val)

        return result

    # def topView(slef, root):
    #     ans = []

    #     if root is None:
    #         return ans

    #     mpp = {}

    #     q = deque([(root, 0)])

    #     while q:
    #         node, line = q.popleft()

    #         if line not in mpp:
    #             mpp[line] = node.val

    #         if node.left:
    #             q.append((node.left, line - 1))

    #         if node.right:
    #             q.append((node.right, line + 1))

    #     for i in sorted(mpp):
    #         ans.append(mpp[i])

    #     return ans 