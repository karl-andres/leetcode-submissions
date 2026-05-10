# Last updated: 5/10/2026, 5:00:48 PM
class Solution:
    def isPalindrome(self, s: str) -> bool:
        filtered_string = ""

        for c in s:
            if c.isalnum():
                filtered_string += c.lower()
        
        length_string = len(filtered_string)
        l = 0
        r = len(filtered_string) - 1
        if length_string % 2 == 0:
            while l < r:
                if filtered_string[l] != filtered_string[r]:
                    return False
                
                l += 1
                r -= 1
        else:
            while l <= r:
                if filtered_string[l] != filtered_string[r]:
                    return False
                
                l += 1
                r -= 1
        
        return True