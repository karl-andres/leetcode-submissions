# Last updated: 5/10/2026, 4:56:23 PM
class Solution:
    def evalRPN(self, tokens):
        stack = []

        for c in tokens:
            if c == "+":
                temp=stack.pop()+stack.pop()
                stack.append(temp)
            elif c == "-":
                a, b = stack.pop(), stack.pop()
                stack.append(b-a)
            elif c == "*":
                temp=stack.pop() * stack.pop()
                stack.append(temp)
            elif c == "/":
                b, a = stack.pop(), stack.pop()
                stack.append(a // b if a * b > 0 else -(-a // b))

            else:
                stack.append(int(c))

        return stack[0]
