class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        

        rows, cols = len(grid), len(grid[0])
        dirs = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        def dfs(r, c, val):
            if not (0 <= r < rows):
                return
            if not (0 <= c < cols):
                return
            if grid[r][c] != 1:
                return 

            grid[r][c] = 2
            val[0] += 1

            for dr, dc in dirs:
                dfs(dr + r, dc + c, val)
            


        res = 0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    val = [0]
                    dfs(r, c, val)
                    res = max(res, val[0])

        return res

