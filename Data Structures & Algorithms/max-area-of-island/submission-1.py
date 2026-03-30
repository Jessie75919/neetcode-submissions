class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        

        rows, cols = len(grid), len(grid[0])
        dirs = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        def dfs(r, c):
            if not (0 <= r < rows):
                return 0
            if not (0 <= c < cols):
                return 0
            if grid[r][c] != 1:
                return 0

            grid[r][c] = 2
            
            val = 1
            for dr, dc in dirs:
                val += dfs(dr + r, dc + c)
            return val
            

        res = 0
        
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    
                    val = dfs(r, c)
                    res = max(res, val)

        return res

