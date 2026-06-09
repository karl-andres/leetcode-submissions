# Last updated: 6/8/2026, 8:25:37 PM
1# []
2
3class Solution:
4    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
5        stack = []
6
7        for i in range(len(asteroids)):
8            curr_destroyed = 0
9            # positive on left, negative on right (situation where we check collisions)
10            while stack and stack[-1] > 0 and asteroids[i] < 0:
11                if abs(stack[-1]) < abs(asteroids[i]):
12                    stack.pop()
13                elif abs(stack[-1]) > abs(asteroids[i]):
14                    curr_destroyed = 1
15                    break
16                else:
17                    stack.pop()
18                    curr_destroyed = 1
19                    break
20            if not curr_destroyed:
21                stack.append(asteroids[i])
22        
23        return stack