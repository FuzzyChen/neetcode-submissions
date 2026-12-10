class Solution:
    def longestPalindrome(self, s: str) -> str:
        res=""
        for i in range(len(s)):
            #odd length palindrom
            l,r = i,i
            while l>=0 and r<len(s) and s[l] == s[r]:
                curLen = r-l+1
                if curLen > len(res):
                    res = s[l:r+1]
                l -= 1
                r += 1
                
                
            # even case center is 2 chars
            l,r = i,i+1
            while l>=0 and r<len(s) and s[l] == s[r]:
                curLen = r-l+1
                if curLen > len(res):
                    res = s[l:r+1]
                l -= 1
                r += 1
                
        return res