# Last updated: 5/10/2026, 4:55:53 PM
class Solution:
    def numPairsDivisibleBy60(self, time: List[int]) -> int:
        arr = [0] * 60

        for t in time:
            arr[t % 60] += 1

        total = 0

        # remainder 0
        total += arr[0] * (arr[0] - 1) // 2

        # remainders 1–29
        for i in range(1, 30):
            total += arr[i] * arr[60 - i]

        # remainder 30
        total += arr[30] * (arr[30] - 1) // 2

        return total