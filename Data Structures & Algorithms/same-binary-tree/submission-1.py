# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def help(self,p,q):
        if not p and not q:
            return True
        if not p or not q:
            return False
        if p.val != q.val:
            return False
        return self.help(p.left,q.left) and  self.help(p.right,q.right)
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        return self.help(p,q)





        
            
