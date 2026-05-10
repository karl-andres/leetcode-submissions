# Last updated: 5/10/2026, 4:56:04 PM
# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def diameterOfBinaryTree(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: int
        """
        res = 0
        def dfs(node):
            nonlocal res
            if not node:
                return 0
            
            # heights of both left and height node
            left = dfs(node.left)
            right = dfs(node.right)

            # update potential diameter ba
            res = max(res, left + right)

            # return height of node
            return 1 + max(left, right)
        
        dfs(root)
        return res