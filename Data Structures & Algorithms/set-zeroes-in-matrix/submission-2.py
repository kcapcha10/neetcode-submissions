class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        zeroRow = [0] * len(matrix[0])
        numRows = len(matrix)
        zeroCol = set()
        zeroRow = set()
        for i in range(len(matrix)):
            for j, elem in enumerate(matrix[i]):
                if elem == 0:
                    zeroCol.add(j)
                    zeroRow.add(i)
        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                if i in zeroRow or j in zeroCol:
                    matrix[i][j] = 0
        

            

                
        