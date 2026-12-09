class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        # make adj list
        if endWord not in wordList:
            return 0
        def isAdj(w1,w2):
            diff = 0
            for i in range(len(w1)):
                if w1[i]!=w2[i]:
                    diff += 1
            return diff == 1
        
        adjList = [beginWord] + wordList
        adjMap = {word:[] for word in adjList}
        for i in range(len(adjList)):
            for j in range(i+1,len(adjList)):
                if isAdj(adjList[i],adjList[j]):
                    adjMap[adjList[i]].append(adjList[j])
                    adjMap[adjList[j]].append(adjList[i])
        q = deque([beginWord])
        #BFS
        res = 1
        visited = set([beginWord])
        while q:
            for _ in range(len(q)):
                curWord = q.popleft()
                if curWord == endWord:
                    return res
                for nei in adjMap[curWord]:
                    if nei not in visited:
                        visited.add(nei)
                        q.append(nei)
            res += 1
        return 0

