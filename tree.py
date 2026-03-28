# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSymmetric(self, root: Optional[TreeNode]) -> bool:
        # print(root.val)
        # print(root.left.val)
        # print(root.left.right.val)
        def check (a, b):
            if not a and not b:
                return True
            
            if not a or not b:
                return False
            if a.val == b.val:
                print(a,b)
                return check(a.left, b.right) and check(a.right, b.left)

            return False

        check (root.left, root.right)
        return check (root.left, root.right)




        # while root:
        #     if root.left == root.right:
        #         root.

        #     else:
        #         return False


        
