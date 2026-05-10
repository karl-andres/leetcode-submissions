# Last updated: 5/10/2026, 4:55:29 PM
"""
top[0] = list[0][0]
left[0] = list[1][0]
right[0] = list[2][0]
bottom[0] = list[3][0]
"""


class Solution:
    def wordSquares(self, words: List[str]) -> List[List[str]]:
        words.sort()
        res = []
        for (top, left, right, bottom) in permutations(words, 4):
            if top[0] == left[0] and top[3] == right[0]:
                if bottom[0] == left[3] and bottom[3] == right[3]:
                    res.append([top, left, right, bottom])
        return res