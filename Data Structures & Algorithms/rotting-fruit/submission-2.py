class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        cols, rows = len(grid[0]), len(grid)
        fresh = 0
        q = deque()
        mins = 0
        dirs = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    fresh += 1
                if grid[r][c] == 2:
                    q.append((r, c))
        
        while q and fresh > 0:
            for _ in range(len(q)):
                r, c = q.popleft()
                for dr, dc in dirs:
                    nr, nc = r + dr, c + dc
                    if 0 <= nc < cols and 0 <= nr < rows and grid[nr][nc] == 1:
                        fresh -= 1
                        q.append((nr, nc))
                        grid[nr][nc] = 2
            mins += 1
        return mins if fresh == 0 else -1
                
            
