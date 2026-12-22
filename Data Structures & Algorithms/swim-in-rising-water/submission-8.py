import heapq
class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        
        m, n = len(grid), len(grid[0])
        directions = ((1, 0), (0, 1), (-1, 0), (0, -1))

        heap = [(0, 0, 0)]
        visited = set()
        maximum = 0

        while heap:
            w, i, j = heapq.heappop(heap)

            if (i, j) in visited:
                continue
            
            visited.add((i, j))
            maximum = max(maximum, grid[i][j])

            if i == m - 1 and j == n - 1:
                return maximum

            for dx, dy in directions:
                n_i, n_j = i + dx, j + dy

                if not -1 < n_i < m:
                    continue

                if not -1 < n_j < n:
                    continue
                
                if (n_i, n_j) in visited:
                    continue
                
                heapq.heappush(heap, (grid[n_i][n_j], n_i, n_j))
