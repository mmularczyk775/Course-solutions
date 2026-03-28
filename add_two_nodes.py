# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        # print(l1)
        wynik = ListNode(0)
        obecny = wynik
        skok = 0
        
        while l1 or l2 or skok:
            a = l1.val if l1 else 0
            b = l2.val if l2 else 0
            # print (a,b)
            
            
            suma = a+b+skok
            if suma >= 10:
                reszta = suma- 10
                suma = suma - reszta
                skok =1

            else:
                reszta = a+b+skok
                skok =0

            
            nowy = ListNode(reszta)
            obecny.next = nowy
            obecny = obecny.next
            print(wynik)
            

            if l1: l1 = l1.next
            if l2: l2 = l2.next
        
        print(wynik)



        return wynik.next



