class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:

        n = len(s)
        dp = [False] * (n + 1)
        dp[-1] = True

        for i in reversed(range(n)):

            for word in wordDict:

                m = len(word)

                if s[i:i+m] == word:
                    if dp[i+m]:
                        dp[i] = True
        
        return dp[0]
        
        def dfs(i):

            if i == n:
                return True
            
            if dp[i] != -1:
                if dp[i] == 0:
                    return False
                else:
                    return True
            
            for word in wordDict:

                m = len(word)

                if s[i:i+m] == word:
                    if dfs(i+m):
                        dp[i] = 1
                        return True
            
            dp[i] = 0
            return False

        return dfs(0)
