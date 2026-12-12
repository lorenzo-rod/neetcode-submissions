class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        
        n = len(cost)
        dp = 0
        dp_1 = 0
        dp_2 = 0

        for i in reversed(range(n)):

            dp = cost[i] + min(dp_1, dp_2)
            tmp = dp_1
            dp_2, dp_1 = dp_1, dp
        
        return min(dp, tmp)
