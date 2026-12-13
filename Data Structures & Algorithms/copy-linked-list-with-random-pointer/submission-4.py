"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        
        dict1={None:None}
        cur=head
        while cur:
            dict1[cur]=Node(cur.val)
            cur=cur.next
        for old, new in dict1.items():
            if old is None:
                continue
            new.next=dict1[old.next]
            new.random=dict1[old.random]
        return dict1[head]    

        


