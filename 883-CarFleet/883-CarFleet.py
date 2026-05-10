# Last updated: 5/10/2026, 4:55:56 PM
class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []
        pairs = []

        for i in range(len(position)):
            pairs.append([position[i], speed[i]])
        
        pairs.sort(reverse=True)
    
        for i, pair in enumerate(pairs):
            time = (target - pair[0]) / pair[1]
            if not stack or stack[-1] < time:
                stack.append(time)
            
        return len(stack)