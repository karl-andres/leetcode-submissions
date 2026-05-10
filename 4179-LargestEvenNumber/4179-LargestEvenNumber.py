# Last updated: 5/10/2026, 4:55:29 PM
class Solution:
    def largestEven(self, s: str) -> str:
        rightmost_two = s.rfind('2')

        return s[:rightmost_two + 1]