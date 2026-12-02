class Solution:
    def partition(self, s: str) -> List[List[str]]:
        def isP(l,r):
            while l<r:
                if s[l] == s[r]:
                    l, r = l+1, r-1
                    continue
                else:
                    return False
            return True
        res, part = [], []
        def backtrack(start):
            if start == len(s):
                res.append(part.copy())
            
            for i in range(start,len(s)):
                if isP(start,i):
                    part.append(s[start:i+1])
                    backtrack(i+1)
                    part.pop()
            
        backtrack(0)
        return res
