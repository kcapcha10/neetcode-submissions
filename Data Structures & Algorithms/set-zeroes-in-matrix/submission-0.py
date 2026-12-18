class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        zeroRow = [0] * len(matrix[0])
        numRows = len(matrix)
        zeroPresent = []
        for i in range(len(matrix)):
            for j, elem in enumerate(matrix[i]):
                if elem == 0:
                    zeroPresent.append([i, j])
        for zero in zeroPresent:
            matrix[zero[0]] = zeroRow
            for c in range(0, numRows):
                matrix[c][zero[1]] = 0
        