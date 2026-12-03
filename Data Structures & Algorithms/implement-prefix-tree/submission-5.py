class TrieNode:
    def __init__(self):
        self.children = [None] * 26
        self.isEnd = False


class PrefixTree:

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        cur = self.root
        for ch in word:
            chIndex = ord(ch)-ord('a')
            if not cur.children[chIndex]:
                cur.children[chIndex] = TrieNode()
            cur = cur.children[chIndex]
            
        cur.isEnd = True

    def search(self, word: str) -> bool:
        cur = self.root
        for ch in word:
            chIndex = ord(ch)-ord('a')
            if not cur.children[chIndex]:
                return False
            else:
                cur = cur.children[chIndex]
        return cur.isEnd

    def startsWith(self, prefix: str) -> bool:
        cur = self.root
        for ch in prefix:
            chIndex = ord(ch)-ord('a')
            if not cur.children[chIndex]:
                return False
            else:
                cur = cur.children[chIndex]
        return True
        
        