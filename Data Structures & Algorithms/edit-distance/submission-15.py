import math
class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        
        n1, n2 = len(word1), len(word2)
        memo = {}

        def dfs(i, j):

            if (i, j) in memo:
                return memo[(i, j)]

            if i == n1:
                return n2 - j
            
            if j == n2:
                return n1 - i
            
            res = math.inf

            if word1[i] == word2[j]:
                res = min(res, dfs(i+1, j+1))

            a = 1 + dfs(i+1, j)
            b = 1 + dfs(i+1, j+1)
            c = 1 + dfs(i, j+1)
            res = min(res, a, b, c)

            memo[(i, j)] = res
            return res

        return dfs(0, 0)
