class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        
        n, m = len(text1), len(text2)

        if n < m:
            n, m = m, n
            text1, text2 = text2, text1

        matrix = {}

        def dfs(i, j):
            if i == n or j == m:
                return 0
            if (i, j) in matrix:
                return matrix[(i, j)]
            
            if text1[i] == text2[j]:
                matrix[(i, j)] = 1 + dfs(i+1, j+1)
            else:
                matrix[(i, j)] = max(dfs(i+1, j), dfs(i, j+1))
            
            return matrix[(i, j)]
        
        return dfs(0, 0)
