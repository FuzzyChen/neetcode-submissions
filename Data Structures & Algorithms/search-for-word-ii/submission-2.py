class TrieNode:
    def __init__(self):
        self.children = {}
        self.isEnd = False
    def addWord(self,word:str):
        cur = self
        for ch in word:
            if ch not in cur.children:
                cur.children[ch] = TrieNode()
            cur = cur.children[ch]
        cur.isEnd = True


class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = TrieNode()
        for word in words:
            root.addWord(word)
        
        ROWS, COLS = len(board), len(board[0])
        res = set()
        visited = set()
        def dfs(r,c,node,word):
            #Check boundaries
            if min(r,c)<0 or r == ROWS or c == COLS or (r,c) in visited or board[r][c] not in node.children:
                return
            word += board[r][c]
            visited.add((r,c))
            node = node.children[board[r][c]]

            # the current board[r][c] is in node, check isEnd
            if node.isEnd:
                res.add(word)
            # dfs more it could be prefix
            dfs(r+1,c,node,word)
            dfs(r,c+1,node,word)
            dfs(r-1,c,node,word)
            dfs(r,c-1,node,word)
            #undo choice
            visited.remove((r,c))
            word

        for r in range(ROWS):
            for c in range(COLS):
                dfs(r,c,root,"")
        return list(res)
           
