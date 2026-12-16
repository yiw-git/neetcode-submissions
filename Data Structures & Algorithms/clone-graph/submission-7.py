"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        #dict1={}, key is old node, and value is new node
        if node is None:
            return None
        dict1={}
        def dfs(node):
            if node in dict1:
                return dict1[node]
            copied=Node(node.val)
            dict1[node]=copied
            for neighbor in node.neighbors:
                dict1[node].neighbors.append(dfs(neighbor))
            return copied

        dfs(node)
        return dict1[node]


        



