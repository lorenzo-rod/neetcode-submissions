import math
class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:

        dp = [0] * (amount + 1)

        for i in range(amount + 1):

            if i == 0:
                dp[i] == 0
                continue
            
            minimum = math.inf

            for coin in coins:
                a = dp[i - coin] if i - coin > -1 else math.inf
                minimum = min(1 + a, minimum)
            
            dp[i] = minimum
        
        res = dp[amount]
        return res if res != math.inf else -1
