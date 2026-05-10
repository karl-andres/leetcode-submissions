# Last updated: 5/10/2026, 5:00:47 PM
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        res = []
        if not root:
            return res
        queue = collections.deque([root])
        while queue:
            qLen = len(queue)
            levelArr = []
            for i in range(qLen):
                node = queue.popleft() 
                if node:
                    if node.left:
                        queue.append(node.left)
                    if node.right:
                        queue.append(node.right)
                    levelArr.append(node.val)
            res.append(levelArr)
        
        return res