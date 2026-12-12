class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:

        n = len(s)
        dp = [False] * (n + 1)
        dp[-1] = True

        for i in reversed(range(n)):

            for word in wordDict:

                m = len(word)

                if s[i:i+m] == word and dp[i+m]:
                    dp[i] = True
        
        return dp[0]
