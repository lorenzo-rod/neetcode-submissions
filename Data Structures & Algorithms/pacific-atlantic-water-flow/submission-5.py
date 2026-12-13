class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        
        atlantic = set()
        pacific = set()

        m = len(heights)
        n = len(heights[0])

        directions = ((1, 0), (0, 1), (-1, 0), (0, -1))

        def dfs(i, j, ocean):

            if (i, j) in ocean:
                return
            
            ocean.add((i, j))

            for dx, dy in directions:
                n_i, n_j = i + dx, j + dy

                if not -1 < n_i < m:
                    continue
                
                if not -1 < n_j < n:
                    continue
                
                if heights[n_i][n_j] < heights[i][j]:
                    continue
                
                dfs(n_i, n_j, ocean)
        
        for i in range(m):
            dfs(i, 0, pacific)
            dfs(i, n-1, atlantic)
        
        for j in range(n):
            dfs(0, j, pacific)
            dfs(m-1, j, atlantic)

        res = [list(node) for node in list(pacific & atlantic)]

        return res
