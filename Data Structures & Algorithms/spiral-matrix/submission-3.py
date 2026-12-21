class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        
        m, n = len(matrix), len(matrix[0])
        directions = ((0, 1), (1, 0), (0, -1), (-1, 0))
        visited = set()
        count = 0
        res = []
        i, j = 0, -1

        while len(res) != m*n:

            dx, dy = directions[count % 4]
            i += dx
            j += dy
            
            while True:

                res.append(matrix[i][j])
                visited.add((i, j))
                n_i = i + dx
                n_j = j + dy

                if not -1 < n_i < m:
                    break
                
                if not -1 < n_j < n:
                    break
                
                if (n_i, n_j) in visited:
                    break
                
                i, j = n_i, n_j

            count += 1

        return res
