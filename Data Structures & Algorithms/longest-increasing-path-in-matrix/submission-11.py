class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        
        m, n = len(matrix), len(matrix[0])
        directions = ((1, 0), (0, 1), (-1, 0), (0, -1))
        visited = set()
        memo = {}

        def dfs(i, j):
            
            if (i, j) in visited:
                return 0
            
            if (i, j) in memo:
                return memo[(i, j)]
            
            res = 1
            visited.add((i, j))

            for dx, dy in directions:
                n_i, n_j = i + dx, j + dy

                if not -1 < n_i < m:
                    continue
            
                if not -1 < n_j < n:
                    continue
                
                if matrix[i][j] < matrix[n_i][n_j]:
                    res = max(res, 1 + dfs(n_i, n_j))

            visited.discard((i, j))    

            memo[(i, j)] = res
            return res
        
        res = 0

        for i in range(m):
            for j in range(n):
                res = max(res, dfs(i, j))

        return res

