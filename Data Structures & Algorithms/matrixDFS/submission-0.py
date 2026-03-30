class Solution:
    def countPaths(self, grid: List[List[int]]) -> int:
        
        rows, cols = len(grid), len(grid[0])

        def fn(grid, r, c):
            if min(r, c) < 0:
                return 0

            if rows == r or cols == c:
                return 0

            if grid[r][c] == 1:
                return 0
            
            if r == rows - 1 and c == cols - 1:
                return 1
            
            grid[r][c] = 1

            count = 0

            count += fn(grid, r, c + 1)
            count += fn(grid, r, c - 1)
            count += fn(grid, r + 1, c)
            count += fn(grid, r - 1, c)

            grid[r][c] = 0

            return count

        return fn(grid, 0, 0)




