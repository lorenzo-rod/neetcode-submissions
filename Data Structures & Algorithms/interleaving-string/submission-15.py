class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        
        n1, n2, n3 = len(s1), len(s2), len(s3)

        if n1 + n2 != n3:
            return False

        memo = {}
        
        def dfs(i, j):

            if (i, j) in memo:
                return memo[(i, j)]

            if i == n1 and j == n2:
                return True
            
            if i == n1:
                memo[(i, j)] = s2[j:] == s3[i+j:]
                return memo[(i, j)]
            
            if j == n2:
                memo[(i, j)] = s1[i:] == s3[i+j:]
                return memo[(i, j)]

            a, b = False, False
            
            if s1[i] != s3[i+j] and s2[j] != s3[i+j]:
                memo[(i, j)] = False
                return False
            
            if s1[i] == s3[i+j]:
                a = dfs(i+1, j)

            if s2[j] == s3[i+j]:
                b = dfs(i, j+1)

            memo[(i, j)] = a or b
            return memo[(i, j)]
            
        return dfs(0, 0)
