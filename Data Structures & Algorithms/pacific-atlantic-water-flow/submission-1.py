class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        res = [] # list of coordinate (r,c)
        ROWS, COLS = len(heights), len(heights[0])
        pac,atl = set(),set()

        def dfs(r,c,visited,prevH):
            # if it can flow to the visited( pac or atl)
            if  min(r,c)< 0 or r == ROWS or c ==COLS or (r,c) in visited or heights[r][c]< prevH:
                return 
            visited.add((r,c))
            dfs(r-1,c,visited,heights[r][c])
            dfs(r+1,c,visited,heights[r][c])
            dfs(r,c-1,visited,heights[r][c])
            dfs(r,c+1,visited,heights[r][c])

        # start the dfs
        for r in range(ROWS):
            dfs(r,0,pac,0)
            dfs(r,COLS-1,atl,0)
        for c in range(COLS):
            dfs(0,c,pac,0)
            dfs(ROWS-1,c,atl,0)

        #gather results 
        for r in range(ROWS):
            for c in range(COLS):
                if (r,c) in pac and (r,c) in atl:
                    res.append([r,c])
        return res