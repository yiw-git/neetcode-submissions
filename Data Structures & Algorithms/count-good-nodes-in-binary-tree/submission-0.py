# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        if not root:
            return None
        res=[]
        def helper(node, curmax):
            if node is None:
                return 0
            if node.val>=curmax:
                res.append(node.val)
            helper(node.left, max(curmax, node.val))
            helper(node.right, max(curmax, node.val))
            
 
        helper(root, root.val)
        return len(res)
        
        

