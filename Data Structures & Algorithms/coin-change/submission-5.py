class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # dp 
        # recurrence relation dp[i] =sum(dp[i-coin] for coin in coins)
        # dp[i] = dp[i-1] + dp[i-5] + dp[i-10]
        if amount == 0:
            return 0
        dp = [float("inf")] * (amount+1)
        #base case 
        for coin in coins:
            if coin <= amount:
                dp[coin] = 1
        for v in range(min(coins),amount+1):
            for coin in coins:
                if coin < v:
                    dp[v] = min(dp[v-coin]+1,dp[v])
        print(dp)
        return -1 if dp[amount] == float("inf") else dp[amount]