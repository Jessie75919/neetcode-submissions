class Solution:
    def shortestPath(self, grid: List[List[int]]) -> int:
        
        if grid[0][0] == 1 or grid[-1][-1] == 1:
            return -1

        q = deque()
        q.append((0, 0, 0)) # r, c, dist
        visit = set([(0, 0)])

        dirs = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        R = len(grid)
        C = len(grid[0])


        while q:
            r, c, dist = q.popleft()
            if r == R - 1 and c == C - 1:
                return dist

            for dr, dc in dirs:
                nr, nc = r + dr, c + dc

                if not(0 <= nr < R and 0 <= nc < C):
                    continue
                
                if (nr, nc) in visit:
                    continue
                
                if grid[nr][nc] == 1:
                    continue

                visit.add((nr, nc))
                q.append((nr, nc, dist + 1))

        return -1


        
