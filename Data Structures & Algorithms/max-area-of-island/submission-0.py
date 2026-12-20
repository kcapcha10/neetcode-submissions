from collections import deque 
class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        maxArea = 0
        movements = [(0,1), (0, -1), (-1,0), (1,0)]
        seen = set()
        queue = deque(())
        for i, row in enumerate(grid):
            for j, elem in enumerate(row):
                if (i,j) not in seen and grid[i][j] == 1:
                    curArea = 1
                    seen.add((i,j))
                    queue.append((i,j))
                    while queue:
                        hi, hey = queue.popleft()
                        for dr, dc in movements:
                            nr, nc = hi + dr, hey + dc
                            if 0 <= nr < len(grid) and 0 <= nc < len(row) and grid[nr][nc] == 1 and (nr, nc) not in seen:
                                queue.append((nr,nc))
                                seen.add((nr, nc))
                                curArea += 1
                    maxArea = max(maxArea, curArea)
        return maxArea



        