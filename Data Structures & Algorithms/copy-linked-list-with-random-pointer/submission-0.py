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
        node = head
        mpp = {None:None}
        while node:
            copy = Node(node.val)
            mpp[node] = copy
            node = node.next
        node = head
        while node:
            copy = mpp[node]
            copy.next = mpp[node.next]
            copy.random = mpp[node.random]
            node = node.next
        return mpp[head]

