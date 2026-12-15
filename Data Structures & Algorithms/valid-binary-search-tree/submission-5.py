# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True
        stack=[(root, float('inf'), float('-inf'))]
        while stack:
            node, high, low=stack.pop()
            if node.val>=high or node.val<=low:
                return False
            
            if node.left:
                stack.append((node.left, node.val, low))
            if node.right:
                stack.append((node.right, high,node.val))
        return True
            



