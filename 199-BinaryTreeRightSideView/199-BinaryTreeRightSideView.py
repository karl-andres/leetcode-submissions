# Last updated: 5/10/2026, 4:56:19 PM
# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def rightSideView(self, root):
        queue = collections.deque([root])
        res = []
        while queue:
            qLen = len(queue)
            rightMost = None
            for i in range(qLen):
                node = queue.popleft()
                if node:
                    rightMost = node
                    queue.append(node.left)
                    queue.append(node.right)
            if rightMost:
                res.append(rightMost.val)
            
        return res