# Last updated: 5/10/2026, 4:55:50 PM
class Solution:
    def sumFourDivisors(self, nums: List[int]) -> int:
        res = 0
        for num in nums:
            divisors = set()
            for i in range(1, floor(math.sqrt(num)) + 1):
                if num % i == 0:
                    divisors.add(num // i)
                    divisors.add(i)
                
                if len(divisors) > 4:
                    break
            
            if len(divisors) == 4:
                res += sum(divisors)
        
        return res