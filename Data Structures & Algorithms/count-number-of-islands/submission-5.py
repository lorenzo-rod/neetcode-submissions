class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        m = len(grid)
        n = len(grid[0])

        directions = ((1, 0), (0, 1), (-1, 0), (0, -1))
        res = 0
        
        def dfs(i, j):

            if not -1 < i < m:
                return
            
            if not -1 < j < n:
                return
            
            if grid[i][j] == "0":
                return

            grid[i][j] = "0"

            for dx, dy in directions:
                n_i, n_j = i + dx, j + dy
                dfs(n_i, n_j)
        
        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1":
                    res += 1
                    dfs(i, j)
        
        return res
