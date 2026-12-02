class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        # rules
        col = set()
        posDig = set() # r+c
        negDig = set() # r-c
        board = [["."]*n for _ in range(n)]
        res = []
        def backtrack(r):
            if r == n:
                res.append(["".join(row) for row in board])
                return

            for c in range(n):
                if c in col or (r+c) in posDig or (r-c) in negDig:
                    continue
                # choose
                board[r][c] = "Q"
                col.add(c)
                posDig.add(r+c)
                negDig.add(r-c)
                backtrack(r+1)
                #unchoose
                col.remove(c)
                posDig.remove(r+c)
                negDig.remove(r-c)
                board[r][c] = "."

        backtrack(0)
        return res 
