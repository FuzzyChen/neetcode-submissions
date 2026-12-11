class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        memo = {n:1}
        #dfs with memo = DP

        def dfs(i):
            if i in memo:
                return memo[i]
            if s[i] == "0":
                return 0
            
            res = 0
            #decode one digit
            res += dfs(i+1)
            #decode two digit
            if i<n-1 and 10<=int(s[i:i+2])<=26:
                res += dfs(i+2)
            memo[i] = res
            return res
        
        return dfs(0)
            
