class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        end = len(temperatures) - 1
        stack = []
        answer = [0] * (end + 1)
        for i, temp in enumerate(reversed(temperatures)):
            if not stack:
                stack.append((temp, i))
                continue
            while stack and (stack[-1])[0] <= temp:
                stack.pop()
            if stack:
                answer[end - i] = i - (stack[-1])[1]
            stack.append((temp, i))
        return answer


            
            



        