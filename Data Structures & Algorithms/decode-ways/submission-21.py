class Solution:
    def numDecodings(self, s: str) -> int:
        
        n = len(s)
        dp = [-1] * (n + 2)
        dp[-1], dp[-2] = 1, 1

        for i in reversed(range(n)):

            digit = int(s[i])

            if digit > 2:
                dp[i] = dp[i+1]
            elif digit == 0:
                dp[i] = 0
            elif digit == 1:
                if i + 1 < n:
                    dp[i] = dp[i+1] + dp[i+2]
                else:
                    dp[i] = dp[i+1]
            elif digit == 2:
                if i + 1 < n and -1 < int(s[i+1]) < 7:
                    dp[i] = dp[i+1] + dp[i+2]
                else:
                    dp[i] = dp[i+1]
            
        return dp[0]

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
            