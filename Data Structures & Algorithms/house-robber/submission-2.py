class Solution:
    def rob(self, nums: List[int]) -> int:
        # recurrence relation
        # dp(i) stands for the maximum money we can in house i
        # dp(i) = max(dp(i-1),dp(i-2)+ nums(i)) 
        n = len(nums)
        #base case
        if n==1:
            return nums[0]
        dp = [0] * n

        
        dp [0] = nums[0]
        dp[1] = max(nums[0], nums[1])

        for i in range(2,n):
            dp[i] = max(dp[i-1],dp[i-2]+ nums[i]) 

        return dp[n-1]