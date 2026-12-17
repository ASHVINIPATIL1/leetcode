# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

class Solution:
    def widthOfBinaryTree(self, root: TreeNode | None) -> int:
        if not root:
            return 0

        ans = 0
        
        q = deque([(root, 0)])

        while q:
            size = len(q)
            mmin = q[0][1]

            first = 0
            last = 0

            for i in range(size):
                node, cur_id = q.popleft()
                
                cur_id -= mmin

                if i == 0:
                    first = cur_id

                if i == size - 1:
                    last = cur_id

                if node.left:
                    q.append((node.left, cur_id*2+1))

                if node.right:
                    q.append((node.right, cur_id*2+2))

            ans = max(ans, last - first + 1)

        return ans

# Time complexity - O(N)
# Space complexity - O(N)