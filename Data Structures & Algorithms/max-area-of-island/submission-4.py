class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        maxR = 0
        res = 0
        rows, cols = len(grid), len(grid[0])
        def dfs(r, c):
            nonlocal res
            if r >= rows or c >= cols or c < 0 or r < 0 or grid[r][c] == 0:
                return
            res += 1
            grid[r][c] = 0
            dfs(r - 1, c)
            dfs(r + 1, c)
            dfs(r, c - 1)
            dfs(r, c + 1)
        
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    res = 0
                    dfs(r, c)
                    maxR = max(maxR, res)
        return maxR