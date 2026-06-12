# Last updated: 6/11/2026, 9:45:58 PM
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None
from collections import deque
class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        queue = deque([root])
        parents = {root:None}

        while  queue:
            node = queue.popleft()

            if node.left:
                queue.append(node.left)
                parents[node.left] = node

            if node.right:
                queue.append(node.right)
                parents[node.right] = node

            if p in parents and q in parents:
                break

        ancestors = set()
        while p:
            ancestors.add(p)
            p = parents[p]
        
        while q:
            if q in ancestors:
                return q
            q = parents[q]
        
        return None
        