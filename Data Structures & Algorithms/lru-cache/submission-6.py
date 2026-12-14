class Node:
    def __init__(self, key=0, value=0):
        self.key=key
        self.val=value
        self.next=None
        self.prev=None

class LRUCache:

    def __init__(self, capacity: int):
        self.nodes={}
        self.capacity=capacity
        
        self.head=Node()
        self.tail=Node()
        self.head.next=self.tail
        self.tail.prev=self.head
        
    def _remove(self,node):
        prior=node.prev
        back=node.next
        prior.next=back
        back.prev=prior
        del self.nodes[node.key]

    def _add(self,node):
        last=self.tail.prev
        last.next=node
        node.prev=last
        node.next=self.tail
        self.tail.prev=node
        self.nodes[node.key]=node
        
    def get(self, key: int) -> int:
        if key not in self.nodes:
            return -1
        else:
            node=self.nodes[key]
            
            self._remove(node)
            self._add(node)
            return node.val
       

    def put(self, key: int, value: int) -> None:
        if key in self.nodes:
            node=self.nodes[key]
            self._remove(node)
            node.val=value
            self._add(node)
        else:
            node=Node(key, value)
            self._add(node)
            if len(self.nodes)>self.capacity:
                first=self.head.next
                self._remove(first)
            


