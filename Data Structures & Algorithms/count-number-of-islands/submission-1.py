from collections import deque
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        numIslands = 0 
        seen = set()
        queue = deque(())
        movements = [(0,1), (0, -1), (-1, 0), (1,0)]
        for i, rowIsland in enumerate(grid):
            for j, elem in enumerate(rowIsland):
                if (i,j) not in seen and elem == "1":
                    numIslands += 1
                    seen.add((i,j))
                    queue.append((i,j))
                    while queue:
                        row, col = queue.pop()
                        for dr, dc in movements:
                            nr, nc = row + dr, col + dc
                            if 0 <= nr < len(grid) and 0 <= nc < len(rowIsland) and grid[nr][nc] == "1" and (nr, nc) not in seen:
                                seen.add((nr, nc))
                                queue.append((nr, nc))
        return numIslands

        
        