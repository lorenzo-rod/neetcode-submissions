class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        
        m, n = len(matrix), len(matrix[0])
        directions = ((0, 1), (1, 0), (0, -1), (-1, 0))
        res = []

        def dfs(i, j, direction):
            
            if not -1 < i < m:
                return
            
            if not -1 < j < n:
                return
            
            if matrix[i][j] == 101:
                return

            res.append(matrix[i][j])
            matrix[i][j] = 101
            
            for k in range(4):
                direction += k
                dx, dy = directions[direction % 4]
                n_i, n_j = i + dx, j + dy
                dfs(n_i, n_j, direction)

        dfs(0, 0, 0)

        return res
