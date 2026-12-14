# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        diameter=0

        def height(node):
            nonlocal diameter
            if node is None:
                return 0

            if node.left:
                h1=height(node.left)
            else:
                h1=0
                
            if node.right:
                h2=height(node.right)
            else:
                h2=0
            
            diameter=max(diameter, h1+h2)
            
            return 1+max(h1,h2)

        height(root)

        return diameter



