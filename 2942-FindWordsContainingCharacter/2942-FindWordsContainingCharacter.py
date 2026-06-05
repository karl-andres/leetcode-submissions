# Last updated: 6/4/2026, 8:24:49 PM
1"""
2Given:
3words = ["don", "carlo", "dick"]
4x = "d"
5
6
7
8end vlaue:
9ans = [0, 2]
10[1,2,3,4,5,6]
11 i 
12 j 
13"""
14
15class Solution:
16    def findWordsContaining(self, words: List[str], x: str) -> List[int]:
17        ans = []
18
19        for i in range(len(words)):
20            word = words[i]
21            if x in word:
22                ans.append(i)
23        
24        return ans