# Last updated: 5/10/2026, 5:00:49 PM
class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        res = []
        subset = []
        def dfs(i):
            if i >= len(nums):
                res.append(subset.copy())
                return
            subset.append(nums[i])
            dfs(i + 1)

            subset.pop()    
            dfs(i + 1)
            return
        
        dfs(0)
        return res