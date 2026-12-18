# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:

        self.diameter = 0
        def height(root):
            if not root:
                return 0
            left = height(root.left)
            right = height(root.right)

            self.diameter = max(self.diameter,right +left)

            return 1 + max(left,right)
        height(root)
        return self.diameter



        """
        self.ans=0
        def depth(root):
            if root == None:
                return 0
            l =depth(root.left)
            r =depth(root.right)
            self.ans = max(self.ans,l+r)
            return 1+max(l,r)
        depth(root)
        return self.ans
        """
        


        