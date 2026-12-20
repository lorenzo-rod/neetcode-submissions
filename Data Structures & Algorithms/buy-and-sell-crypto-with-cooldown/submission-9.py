class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        n = len(prices)
        memo = {}

        def dfs(i, bought):

            if (i, bought) in memo:
                return memo[(i, bought)]

            if i >= n:
                return 0
            
            if bought:
                memo[(i, bought)] = max(dfs(i+2, False) + prices[i], dfs(i+1, True))
            else:
                memo[(i, bought)] = max(dfs(i+1, True) - prices[i], dfs(i+1, False))
            
            return memo[(i, bought)]
            
        return dfs(0, False)
