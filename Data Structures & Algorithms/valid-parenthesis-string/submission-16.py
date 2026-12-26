class Solution:
    def checkValidString(self, s: str) -> bool:
        
        n = len(s)
        memo = {}

        def dfs(i, openings):

            if openings < 0:
                return False

            if i >= n:
                return openings == 0

            if (i, openings) in memo:
                return memo[(i, openings)]
            
            res = False

            if s[i] == '(':
                res = dfs(i+1, openings+1)
            elif s[i] == ')':
                res = dfs(i+1, openings-1)
            else:
                res = dfs(i+1, openings) or dfs(i+1, openings+1) or dfs(i+1, openings-1)

            memo[(i, openings)] = res
            return res
        
        return dfs(0, 0)
            
