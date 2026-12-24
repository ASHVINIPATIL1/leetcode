# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:

    def countNodes(self, root: TreeNode | None) -> int:
        if root is None:
            return 0

        lh = self.findHeightLeft(root)
        rh = self.findHeightRight(root)


        if lh == rh:
            return (1 << lh) - 1

        return 1 + self.countNodes(root.left) + self.countNodes(root.right)

    def findHeightLeft(self, node):
        hght = 0

        while node:
            hght += 1
            node = node.left

        return hght
        
    def findHeightRight(self, node):
        hght = 0

        while(node):
            hght += 1
            node = node.right

        return hght
    