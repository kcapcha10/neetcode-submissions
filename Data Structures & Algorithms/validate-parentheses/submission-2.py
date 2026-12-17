class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for ch in s:
            if ch == ")":
                if stack and stack[-1] == "(":
                    stack.pop()
                else:
                    return False
            if ch == "}":
                if stack and stack[-1] == "{":
                    stack.pop()
                else:
                    return False
            if ch == "]":
                if stack and stack[-1] == "[":
                    stack.pop()
                else:
                    return False
            if ch == "(" or ch == "{" or ch == "[":
                stack.append(ch)
        return len(stack) == 0
        