from collections import deque
class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        queue = deque(())
        movements = ((0,1), (0, -1), (-1, 0), (1,0))
        for i, row in enumerate(grid):
            for j, elem in enumerate(row):
                if elem == 0:
                    queue.append((i, j))
        while queue:
            r, c = queue.popleft()
            for dr, dc in movements:
                nr, nc = r + dr, c + dc
                if 0 <= nr < len(grid) and 0 <= nc < len(grid[0]) and grid[nr][nc] == 2147483647:
                    grid[nr][nc] = grid[r][c] + 1
                    queue.append((nr, nc))
                                    
        





        