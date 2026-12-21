class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        
        m, n = len(matrix), len(matrix[0])
        directions = ((0, 1), (1, 0), (0, -1), (-1, 0))
        visited = set()
        res = []

        def dfs(i, j, direction):

            if (i, j) in visited:
                return
            
            if not -1 < i < m:
                return
            
            if not -1 < j < n:
                return

            visited.add((i, j))
            res.append(matrix[i][j])
            
            for k in range(4):
                direction += k
                dx, dy = directions[direction % 4]
                n_i, n_j = i + dx, j + dy
                dfs(n_i, n_j, direction)

        dfs(0, 0, 0)

        return res
