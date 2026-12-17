class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for token in tokens:
            if token == "+":
                first = int(stack.pop())
                second = int(stack.pop())
                stack.append(second + first)
            elif token == "-":
                first = int(stack.pop())
                second = int(stack.pop())
                stack.append(second - first)
            elif token == "*":
                first = int(stack.pop())
                second = int(stack.pop())
                stack.append(second * first)
            elif token == "/":
                first = int(stack.pop())
                second = int(stack.pop())
                stack.append(int(second / first))
            else:
                stack.append(token)
        return int(stack[-1])

         