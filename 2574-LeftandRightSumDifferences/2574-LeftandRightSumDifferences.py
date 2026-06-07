# Last updated: 6/7/2026, 7:47:26 PM
1# [10, 4, 8, 3]
2# [0, 10, 14, 22]
3class Solution:
4    def leftRightDifference(self, nums: List[int]) -> List[int]:
5        leftSum = [0] * len(nums)
6        rightSum = [0] * len(nums)
7        answer = [0] * len(nums)
8
9        # left sum
10        for i in range(1, len(nums)):
11            leftSum[i] = leftSum[i - 1] + nums[i - 1]
12        
13        # right sum
14        for j in range(len(nums) - 2, -1, -1):
15            rightSum[j] = rightSum[j + 1] + nums[j + 1]
16        
17        # answer
18        for k in range(len(answer)):
19            answer[k] = abs(leftSum[k] - rightSum[k])
20        
21        return answer