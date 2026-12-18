# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def countNodes(self, root: TreeNode | None) -> int:
        return self.count(root)
    def count(self,root):

        if not root:
            return 0

        left = self.count(root.left)
        right = self.count(root.right)

        return left + right + 1

        
        

        