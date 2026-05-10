# Last updated: 5/10/2026, 4:55:48 PM
# subarray length n must be n >= k
# [1,1,2,1,1,1,1,1,1,1]
class Solution:
    def numberOfSubarrays(self, nums: List[int], k: int) -> int:
        for i in range(len(nums)):
            if nums[i] % 2 == 0:
                nums[i] = 0
            else:
                nums[i] = 1
        prefix_count = defaultdict(int)
        prefix_count[0] = 1
        prefix = 0
        res = 0
        for num in nums:
            prefix += num
            res += prefix_count[prefix - k]
            prefix_count[prefix] += 1
        
        return res    