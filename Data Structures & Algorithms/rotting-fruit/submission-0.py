from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        minutes = 0
        oldMin = 0
        totalOnes = 0
        queue = deque()
        movements = ((0,1), (0, -1), (1,0), (-1, 0))
        for i, row in enumerate(grid):
            for j, elem in enumerate(row):
                if elem == 2:
                    queue.append((i,j, minutes))
                if elem == 1:
                    totalOnes += 1
        while queue:
            r, c, minute = queue.popleft()
            if oldMin != minute:
                minutes += 1
                oldMin = minute
            for dr, dc in movements:
                nr, nc = r + dr, c + dc
                if 0 <= nr < len(grid) and 0 <= nc < len(grid[0]) and grid[nr][nc] == 1:
                    grid[nr][nc] = 2
                    queue.append((nr, nc, minute + 1))
                    totalOnes -= 1
        if totalOnes != 0:
            return -1
        return minutes

        