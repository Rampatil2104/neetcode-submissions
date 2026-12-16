# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def help(self,root):
        if not root:return 0
        lefts = self.help(root.left)
        rights = self.help(root.right)
        return 1+max(lefts,rights)
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        
        return self.help(root)
        