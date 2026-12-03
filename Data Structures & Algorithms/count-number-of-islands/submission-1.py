class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        res = 0
        ROWS,COLS = len(grid),len(grid[0])
        visited = set()
        directions = [(1,0),(-1,0),(0,1),(0,-1)]
        #BFS
        def bfs(r,c):
            
            visited.add((r,c))
            q = deque([(r,c)])
            grid[r][c] = "0"
            while q:
                curR,curC = q.popleft()
                for dr,dc in directions:
                    nr,nc = curR+dr, curC+dc
                    if min(nr,nc)<0 or nr==ROWS or nc == COLS or (nr,nc) in visited or grid[nr][nc] == "0":
                        continue
                    else:
                        q.append((nr,nc))
                        visited.add((nr,nc))

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "1" and (r,c) not in visited:
                    res += 1
                    bfs(r,c)
        return res