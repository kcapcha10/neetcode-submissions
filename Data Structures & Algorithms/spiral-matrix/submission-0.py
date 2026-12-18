class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        answer = []
        top, bottom = 0, len(matrix) - 1
        left, right = 0, len(matrix[0]) - 1
        while top <= bottom and left <= right:
            for elem in range(left, right + 1):
                answer.append(matrix[top][elem])
            top += 1

            for elem in range(top, bottom + 1):
                answer.append(matrix[elem][right])
            right -= 1

            if top <= bottom:
                for elem in range(right, left - 1, -1):
                    answer.append(matrix[bottom][elem])
                bottom -= 1
            
            if left <= right:
                for elem in range(bottom, top - 1, -1):
                    answer.append(matrix[elem][left])
                left += 1
        
        return answer

        



            

            

            


        