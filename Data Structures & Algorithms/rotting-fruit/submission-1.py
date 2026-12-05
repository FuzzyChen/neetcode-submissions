class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        fresh = 0
        visited = set()
        ROWS, COLS = len(grid), len(grid[0])
        time = 0
        q = deque()
        # init the q 
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    fresh += 1
                elif grid[r][c] == 2:
                    q.append([r,c])
                    visited.add((r,c))
        
        #BFS
        directions = [[1,0],[-1,0],[0,1],[0,-1]]
        while q and fresh > 0:
            for _ in range(len(q)):
                r,c = q.popleft()
                for dr,dc in directions:
                    nr,nc = r+dr, c+dc
                    if (nr,nc) in visited or min(nc,nr)<0 or nr == ROWS or nc == COLS or grid[nr][nc]==0:
                        continue
                    visited.add((nr,nc))
                    q.append([nr,nc])
                    fresh -= 1
            time += 1
        return time if fresh == 0 else -1
