from collections import defaultdict
import heapq
class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        
        n = len(points)
        graph = defaultdict(list)

        for i in range(n):
            for j in range(i+1, n):
                x1, y1 = points[i]
                x2, y2 = points[j]
                cost = abs(x1 - x2) + abs(y1 - y2)
                graph[(x1, y1)].append((cost, x2, y2))
                graph[(x2, y2)].append((cost, x1, y1))

        res = 0
        visited = set()
        heap = [(0, points[0][0], points[0][1])]

        while heap:
            c, x1, y1 = heapq.heappop(heap)

            if (x1, y1) in visited:
                continue
            
            visited.add((x1, y1))
            res += c

            for c, x2, y2 in graph[(x1, y1)]:

                if (x2, y2) not in visited:
                    heapq.heappush(heap, (c, x2, y2))

        return res
