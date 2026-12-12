class Solution:
    def rob(self, nums: List[int]) -> int:
        
        n = len(nums)

        if n == 1:
            return nums[0]

        nums1 = nums[:-1]
        nums2 = nums[1:]

        dp1 = [-1] * (n-1)
        dp2 = dp1[:]

        def dfs(i, money, dp):

            if i >= len(money):
                return 0

            if dp[i] != -1:
                return dp[i]
            
            dp[i] = max(money[i] + dfs(i+2, money, dp), dfs(i+1, money, dp))
            return dp[i]

        return max(dfs(0, nums1, dp1), dfs(0, nums2, dp2))

