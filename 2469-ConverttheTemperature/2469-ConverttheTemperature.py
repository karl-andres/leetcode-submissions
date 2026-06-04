# Last updated: 6/4/2026, 7:56:48 PM
1"""
2ur given a positive number n (1 <= n <= 10^5)
3
41... n
5ith
6
7
8test case: n = 7
9
101 - 7
111,2,3,4,5,6,7
12
13ans = ["1", "2", "Fizz", "4", "Buzz", "Fizz", "7"]
14
15ans.append("1")
16
17
18
19"""
20
21class Solution:
22    def fizzBuzz(self, n: int) -> List[str]:
23        ans = []
24        for i in range(1, n + 1): 
25            if i % 15 == 0:
26                ans.append("FizzBuzz")
27            elif i % 3 == 0:
28                ans.append("Fizz")
29            elif i % 5 == 0:
30                ans.append("Buzz")
31            else:
32                ans.append(str(i))
33
34        return ans