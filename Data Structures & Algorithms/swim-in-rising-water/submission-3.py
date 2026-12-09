class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        n = len(grid)
        visited = set()
        minHeap = [(grid[0][0],0,0)]
        directions = [[1,0],[0,1],[-1,0],[0,-1]]
        t  = 0
        while minHeap:
            curHeight,r,c = heapq.heappop(minHeap)
            if (r,c) in visited:
                continue
            t = max(t,curHeight)

            if r == n-1 and c == n-1:
                return t
            visited.add((r,c))

            for dr,dc in directions:
                nr,nc = r+dr, c+dc 
                if min(nc,nr) < 0 or nc == n or nr ==n or (nr,nc) in visited:
                    continue
                heapq.heappush(minHeap,(grid[nr][nc],nr,nc))