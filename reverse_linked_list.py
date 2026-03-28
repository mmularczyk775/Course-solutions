# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        print(head)
        # print(head.val)
        # print(head.next.val)
        # a = ListNode
        v = head
        output = None
        while v:
            a = v.next
            v.next = output
            output = v
            v = a
            # print (a)
            # print(output)
            # print(v)
            
        return output
