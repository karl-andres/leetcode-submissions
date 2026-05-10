# Last updated: 5/10/2026, 4:55:47 PM
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxProduct(self, root: Optional[TreeNode]) -> int:
        def total_sum(node):
            if not node:
                return 0
            tree_sum = node.val

            # calculate subtree sums
            tree_sum += total_sum(node.left)
            tree_sum += total_sum(node.right)
            return tree_sum

        total = total_sum(root)

        res = 0

        def calc_max(node):
            nonlocal res
            nonlocal total
            if not node:
                return 0    
            
            tree_sum = node.val

            # calculate subtree sums
            tree_sum += calc_max(node.left)
            tree_sum += calc_max(node.right)
            res = max(res, (total - tree_sum) * tree_sum)
            return tree_sum
        calc_max(root)
        return res % (10*10*10*10*10*10*10*10*10 + 7)