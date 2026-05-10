# Last updated: 5/10/2026, 4:56:09 PM
class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        num = 0
        for c in s:
            if c.isdigit():
                num = num * 10 + int(c)
            elif c == '[':
                stack.append(num)
                stack.append(c)
                num = 0
            elif c == ']':
                builder = ""
                while stack[-1] != '[':
                    s_val = stack.pop()
                    builder = s_val + builder
                stack.pop() # remove [ from stack
                num_val = stack.pop()
                builder = builder * num_val
                stack.append(builder)
            else:
                stack.append(c)
        return "".join(stack)