class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        memo = {
            "":True
        }
        # top down dp

        def dfs(leftString):
            if leftString in memo:
                return memo[leftString]
            for i in range(len(leftString)):
                if  leftString[:i+1] in wordDict:
                    if dfs(leftString[i+1:]):
                        memo[leftString] = True
                        return True
            memo[leftString] = False
            return False
        return dfs(s)

