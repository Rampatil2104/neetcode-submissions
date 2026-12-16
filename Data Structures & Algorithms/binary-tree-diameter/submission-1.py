# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def help(self,root):
        if not root: return 0
        left = self.help(root.left)
        right = self.help(root.right)
        self.length = max(self.length, left+right)
        return 1+max(left,right)
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        #imagine a U left +right +1
        #length =  left+right
        #return 1+max(left,right)
        # return max left and right
        self.length = 0
        self.help(root)
        return self.length