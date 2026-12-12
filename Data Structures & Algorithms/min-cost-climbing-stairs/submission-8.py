class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        
        n = len(cost)
        dp = dp_1 = dp_2 = 0

        for i in reversed(range(n)):

            dp = cost[i] + min(dp_1, dp_2)
            if i != 0:
                dp_2, dp_1 = dp_1, dp
        
        return min(dp, dp_1)
