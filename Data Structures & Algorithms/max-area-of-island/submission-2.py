class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        
        rows, cols = len(grid), len(grid[0])
        dirs = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        def bfs(r, c):
            q = deque()
            q.append((r, c))
            grid[r][c] = 2

            val = 1
            while q:
                row, col = q.popleft()
                for dr, dc in dirs:
                    rn, cn = dr + row, dc + col
                    if not (0 <= rn < rows):
                        continue
                    if not (0 <= cn < cols):
                        continue
                    if grid[rn][cn] != 1:
                        continue

                    val += 1
                    q.append((rn, cn))
                    grid[rn][cn] = 2
            
            return val



        res = 0

        for r in range(rows):
            for c in range(cols):

                if grid[r][c] == 1:
                    val = 0
                    val += bfs(r, c)
                    res = max(res, val)

        return res
