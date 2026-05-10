# Last updated: 5/10/2026, 4:55:40 PM
class Solution(object):
    def evaluate(self, s, knowledge):
        # 1. Convert the list to a dictionary for O(1) lookups
        d = {k: v for k, v in knowledge}
        
        res = []
        i = 0
        while i < len(s):
            if s[i] == '(':
                # Find the end of the key
                j = i + 1
                while s[j] != ')':
                    j += 1
                
                # Extract the key name between ( and )
                key = s[i+1:j]
                
                # Use .get() to provide "?" if the key isn't found
                res.append(d.get(key, "?"))
                
                # Move the pointer to the character after ')'
                i = j + 1
            else:
                # Regular character, just append it
                res.append(s[i])
                i += 1
                
        return "".join(res)