# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        inMap = {}

        for i in range(len(inorder)):
            inMap[inorder[i]] = i

        def build(preStart, preEnd, inStart, inEnd):
            
            if preStart > preEnd or inStart > inEnd:
                return None

            root = TreeNode(preorder[preStart])

            inRoot = inMap[root.val]

            numsLeft = inRoot - inStart

            root.left = build(preStart + 1, preStart + numsLeft, inStart, inRoot - 1)

            root.right = build(preStart + numsLeft + 1, preEnd, inRoot + 1, inEnd)

            return root

        return build(0, len(preorder) - 1, 0, len(inorder) - 1)