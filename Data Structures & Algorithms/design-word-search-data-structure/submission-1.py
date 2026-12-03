class TrieNode:
    def __init__(self):
        self.children = [None] * 26
        self.isEnd = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        cur = self.root
        for ch in word:
            chIndex = ord(ch) - ord('a')
            if not cur.children[chIndex]:
                cur.children[chIndex] = TrieNode()
            cur = cur.children[chIndex]
        cur.isEnd = True

    def search(self, word: str) -> bool:
        cur = self.root
        def backtrack(node,index):
            if index == len(word):
                return node.isEnd

            if word[index] == ".":
                # go to next level search
                for childNode in node.children:
                    if childNode and backtrack(childNode,index+1):
                        return True
                return False
            chIndex = ord(word[index]) - ord('a')
            # if the 
            if node.children[chIndex] == None:
                return False
            return backtrack(node.children[chIndex],index+1)
        return backtrack(cur,0)
            
        
        
