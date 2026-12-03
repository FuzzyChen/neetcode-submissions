class TrieNode:
    def __init__(self):
        self.children = {}
        self.isEnd = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        cur = self.root
        for ch in word:
            if ch not in cur.children:
                cur.children[ch] = TrieNode()
            cur = cur.children[ch]
        cur.isEnd = True

    def search(self, word: str) -> bool:
        cur = self.root
        def backtrack(node,index):
            if index == len(word):
                return node.isEnd

            if word[index] == ".":
                # go to next level search
                for childNode in node.children:
                    if node.children[childNode] and backtrack(node.children[childNode],index+1):
                        return True
                return False
            # if the 
            if word[index] not in node.children:
                return False
            return backtrack(node.children[word[index]],index+1)
        return backtrack(cur,0)
            
        
        
