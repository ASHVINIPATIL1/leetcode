# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSymmetric(self, root: TreeNode | None) -> bool:
        def isSymmetricHelp(left, right):
            if left == None or right == None:
                return left == right

            if left.val != right.val:
                return False

            return isSymmetricHelp(left.left, right.right) and isSymmetricHelp(left.right, right.left)
            
        return root == None or isSymmetricHelp(root.left, root.right)
