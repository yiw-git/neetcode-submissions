# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        flag=True
        def helper(node1, node2):
            nonlocal flag
            if node1 is None and node2 is None:
                return
            if node1 is None and node2 is not None:
                flag=False
                return
            if node2 is None and node1 is not None:
                flag=False    
                return
            if node1.val==node2.val:
                helper(node1.left, node2.left)
                helper(node1.right, node2.right)
            else:
                flag=False
        helper(p,q)
        return flag
            


