from collections import deque
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        numIslands = 0
        offsets = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        seen = set()
        queue = deque([])
        for i, row in enumerate(grid):
            for j, elem in enumerate(row):
                if (i,j) not in seen and elem == "1":
                    queue.append((i,j))
                    seen.add((i,j))
                    numIslands += 1
                    while queue:
                        hi, yo = queue.popleft()
                        for dr, dc in offsets:
                            nr, nc = hi + dr, yo + dc
                            if 0 <= nr < len(grid) and 0 <= nc < len(row) and grid[nr][nc] == "1" and (nr, nc) not in seen:
                                queue.append((nr, nc))
                                seen.add((nr, nc))
        return numIslands



        
        