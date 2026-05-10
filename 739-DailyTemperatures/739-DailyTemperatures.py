# Last updated: 5/10/2026, 4:56:00 PM
class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        stack = [] # in each index it will be [temperature, index]

        for idx, temp in enumerate(temperatures):
            while stack and stack[-1][0] < temp:
                curTemp, curIdx = stack.pop()
                result = idx - curIdx
                res[curIdx] = result
            stack.append([temp, idx])
        
        return res