class Solution:
    def checkValidString(self, s: str) -> bool:
        
        n = len(s)
        memo = {}

        def dfs(i, openings, closings):

            if (i, openings, closings) in memo:
                return memo[(i, openings, closings)]

            if openings < closings:
                return False

            if i == n:
                return openings == closings

            res = False
            
            if s[i] == "(":
                res = dfs(i+1, openings + 1, closings)
            elif s[i] == ")":
                res = dfs(i+1, openings, closings + 1)
            else:

                a = dfs(i+1, openings, closings)
                b = dfs(i+1, openings + 1, closings)
                c = dfs(i+1, openings, closings + 1)

                res = a or b or c

            memo[(i, openings, closings)] = res
            return res

        return dfs(0, 0, 0)
