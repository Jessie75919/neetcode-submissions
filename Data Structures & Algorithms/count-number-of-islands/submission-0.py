class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        rows, cols = len(grid), len(grid[0])
        
        
        dirs = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        res = 0

        def bfs(r, c):
            q = deque()
            q.append((r, c))
            grid[r][c] = '0'
        
            while q:
                r, c = q.popleft()
                
                for dr, dc in dirs:
                    rn, cn = dr + r, dc + c

                    if not 0 <= rn < rows:
                        continue
                    if not 0 <= cn < cols:
                        continue
                    if grid[rn][cn] == '0':
                        continue
                
                    q.append((rn, cn))  
                    grid[rn][cn] = '0'
        
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == '1':
                    bfs(r, c)
                    res += 1
        
        return res
        
        

        