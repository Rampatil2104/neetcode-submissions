# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        dumy = ListNode()
        dumy.next = head
        prev = dumy
        node = head
        cnt = 0

        while node:
            cnt+=1
            node = node.next
    
        back = cnt-n

        while back:
            prev = prev.next
            back-=1
        node = prev.next
        prev.next = node.next
        return dumy.next
        
