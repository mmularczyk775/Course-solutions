# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        if not root:
            return False
        path = 0
        def count (a, path):
            if not a:
                return False
            path += a.val
            # print(a,path, sep='\n')
            print (a.val, path, sep='\n')
            if not a.left and not a.right and path == targetSum:
                return True
            
            return count(a.left, path) or count(a.right, path)

                

            return False

        return count(root, path)




