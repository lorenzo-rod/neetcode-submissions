class Solution:
    def numDecodings(self, s: str) -> int:
        
        n = len(s)
        dp = 0
        dp_1, dp_2 = 1, 1

        for i in reversed(range(n)):

            digit = int(s[i])

            if digit > 2:
                dp = dp_1
            elif digit == 0:
                dp = 0
            elif digit == 1:
                if i + 1 < n:
                    dp = dp_1 + dp_2
                else:
                    dp = dp_1
            elif digit == 2:
                if i + 1 < n and -1 < int(s[i+1]) < 7:
                    dp = dp_1 + dp_2
                else:
                    dp = dp_1
            
            dp_2, dp_1 = dp_1, dp
            
        return dp
            