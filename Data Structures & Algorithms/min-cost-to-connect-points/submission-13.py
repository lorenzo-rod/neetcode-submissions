from collections import defaultdict
import heapq
class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        
        n = len(points)
        graph = defaultdict(list)
        visited = set()

        for i in range(n):
            for j in range(i+1, n):
                x1, y1 = points[i][0], points[i][1]
                x2, y2 = points[j][0], points[j][1]

                cost = abs(x1 - x2) + abs(y1 - y2)

                graph[(x1, y1)].append((cost, x2, y2))
                graph[(x2, y2)].append((cost, x1, y1))

        heap = [(0, points[0][0], points[0][1])]
        res = 0

        while heap:
            cost, x, y = heapq.heappop(heap)

            if (x, y) in visited:
                continue
            
            res += cost
            visited.add((x, y))

            for cost2, x2, y2 in graph[(x, y)]:
                heapq.heappush(heap, (cost2, x2, y2))

        return res

