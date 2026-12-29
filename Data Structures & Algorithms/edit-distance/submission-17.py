class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        
        m, n = len(word1), len(word2)
        memo = {}

        def dfs(i, j):

            if (i, j) in memo:
                return memo[(i, j)]

            if j == n:
                return m - i
            
            if i == m:
                return n - j
            
            res = 0

            if word1[i] != word2[j]:
                a = dfs(i+1, j)
                b = dfs(i+1, j+1)
                c = dfs(i, j+1)
                res = 1 + min(a, b, c)
            else:
                res = dfs(i+1, j+1)
            
            memo[(i, j)] = res
            return res

        return dfs(0, 0)
