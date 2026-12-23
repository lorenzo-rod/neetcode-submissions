class Solution:
    def checkValidString(self, s: str) -> bool:
        
        n = len(s)
        memo = {}

        def dfs(i, openings):

            if (i, openings) in memo:
                return memo[(i, openings)]

            if openings < 0:
                return False

            if i == n:
                return openings == 0

            res = False
            
            if s[i] == "(":
                res = dfs(i+1, openings + 1)
            elif s[i] == ")":
                res = dfs(i+1, openings - 1)
            else:

                a = dfs(i+1, openings)
                b = dfs(i+1, openings + 1)
                c = dfs(i+1, openings - 1)

                res = a or b or c

            memo[(i, openings)] = res
            return res

        return dfs(0, 0)
