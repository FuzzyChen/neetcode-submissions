class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        res = 0
        ROW,COL = len(grid),len(grid[0])
        visited = set()
        directions = [(1,0),(-1,0),(0,1),(0,-1)]
        def bfs(r,c):
            visited.add((r,c))
            q = deque([(r,c)])
            area = 1
            while q:
                curR,curC = q.popleft()
                for dr,dc in directions:
                    nr,nc = curR + dr, curC + dc
                    if nr<0 or nc<0 or nr>=ROW or nc>=COL or grid[nr][nc] == 0 or (nr,nc) in visited:
                        continue
                    else:
                        q.append((nr,nc))
                        area += 1
                        visited.add((nr,nc))
            return area
                
                

        for r in range(ROW):
            for c in range(COL):
                if grid[r][c] == 1 and (r,c) not in visited:
                    area = bfs(r,c)
                    res = max(res,area)

        return res