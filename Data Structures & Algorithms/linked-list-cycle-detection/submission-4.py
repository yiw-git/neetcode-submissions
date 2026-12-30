class LinkNode:
    def __init__(self, val, next):
        self.val=val
        self.next=next
class Solution:
    def hasCycle(self, head:Optional[ListNode]):

        fast=slow=head
        while fast and fast.next:
            fast=fast.next.next
            slow=slow.next
            if fast==slow:
                return True
        return False

 #On and O1       


        