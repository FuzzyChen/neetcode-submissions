class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        # basic set up 
        ROWS, COLS = len(grid), len(grid[0])
        q = deque()
        visited = set()


        #q start with the treasure chest 
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 0:
                    q.append((r,c))
                    visited.add((r,c))
        dist = 0
        INF = 2147483647
        def addCell(r,c):
            if (r,c) in visited or min(r,c) < 0 or r == ROWS or c== COLS or grid[r][c] ==-1:
                return
            grid[r][c] = dist+1
            visited.add((r,c))
            q.append([r,c])

        while q:
            for _ in range(len(q)):
                r,c = q.popleft()
                addCell(r+1,c)
                addCell(r-1,c)
                addCell(r,c+1)
                addCell(r,c-1)
            dist += 1
        
