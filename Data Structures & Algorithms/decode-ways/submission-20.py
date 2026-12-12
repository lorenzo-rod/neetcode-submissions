class Solution:
    def numDecodings(self, s: str) -> int:
        
        n = len(s)
        dp = [-1] * n

        def dfs(i):

            if i >= n:
                return 1
            
            if dp[i] != -1:
                return dp[i]
            
            digit = int(s[i])

            if digit > 2:
                dp[i] = dfs(i+1)
                return dp[i]
            
            if digit == 0:
                return 0
            
            if digit == 1:
                if i + 1 < n:
                    dp[i] = dfs(i+1) + dfs(i+2)
                    return dp[i]
                else:
                    dp[i] = dfs(i+1)
                    return dp[i]
            
            if digit == 2:
                if i + 1 < n and -1 < int(s[i+1]) < 7:
                    dp[i] = dfs(i+1) + dfs(i+2)
                    return dp[i]
                else:
                    dp[i] = dfs(i+1)
                    return dp[i]
        
        return dfs(0)
            