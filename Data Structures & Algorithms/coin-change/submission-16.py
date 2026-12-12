import math
class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:

        dp = [0] * (amount + 1)
        dp[0] = 0

        for i in range(1, amount + 1):
            
            minimum = math.inf

            for coin in coins:
                a = dp[i - coin] if i - coin > -1 else math.inf
                minimum = min(1 + a, minimum)
            
            dp[i] = minimum
        
        res = dp[amount]
        return res if res != math.inf else -1
