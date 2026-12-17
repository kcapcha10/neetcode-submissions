class Solution:
    def helper(self,matrix: List[List[int]], target: int) -> List[int]:
        hi = len(matrix) - 1
        lo = 0
        lastElem = len(matrix[0]) - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            if matrix[mid][0] == target:
                return []
            if matrix[mid][lastElem] == target:
                return []
            if matrix[mid][0] < target and target < matrix[mid][lastElem]:
                return matrix[mid]
            if matrix[mid][0] < target:
                lo = mid + 1
            else: 
                hi = mid - 1
        return [0]
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        inspectRow = self.helper(matrix, target)
        if not inspectRow:
            return True
        if inspectRow == [0]:
            return False
        hi = len(inspectRow) - 1
        lo = 0 
        while lo < hi:
            mid = (lo + hi) // 2
            if inspectRow[mid] == target:
                return True
            if inspectRow[mid] > target:
                hi = mid 
            else: 
                lo = mid + 1
        if inspectRow[lo] != target:
            return False
        return True


        