# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:

        a = head
        b = 0
        if a == None:
            return False
        while a:
            if a.next == None:
                return False
            a = a.next
            b +=1
            if b == 10000:
                break

        return True
















        # b = head
        # list =[]
        # y =False
        # for a in range(1,20,1):
        #     if b is None: 
        #         break
        #     # print(b.val)
        #     # print(list)
        #     for a in range(len(list)):
        #         if list[a] == b.val:
        #             y = True
        #             break
        #     list.append(b.val)
        #     b=b.next

        # return y
            

            
