class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        res = 0

        for s in tokens:
            if s == "+":
                stack.append(stack.pop() + stack.pop())
            elif s == "-":
                a, b = stack.pop(), stack.pop()
                stack.append(b - a)
            elif s == "*":
                stack.append(stack.pop() * stack.pop())
            elif s == "/":
                a, b = stack.pop(), stack.pop()
                stack.append(int(b / a))
            else:
                stack.append(int(s))
            
        return stack[0]
