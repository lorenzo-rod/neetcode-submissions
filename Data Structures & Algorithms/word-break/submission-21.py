class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:

        n = len(s)
        dp = [-1] * (n)
        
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
