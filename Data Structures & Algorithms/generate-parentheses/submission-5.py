class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        
        combination = []
        res = []

        def dfs(opened, closed):
            if len(combination) == 2*n:
                res.append("".join(combination))
                return
            
            if opened < n:
                combination.append("(")
                dfs(opened+1, closed)
                combination.pop()
            
            if closed < opened:
                combination.append(")")
                dfs(opened, closed+1)
                combination.pop()
        
        dfs(0, 0)

        return res