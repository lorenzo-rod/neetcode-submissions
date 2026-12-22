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
                graph[i].append((cost, j))
                graph[j].append((cost, i))

        res = 0
        visited = set()
        heap = [(0, 0)]

        while heap:
            c, node = heapq.heappop(heap)

            if node in visited:
                continue
            
            visited.add(node)
            res += c

            for c, nei in graph[node]:

                if nei not in visited:
                    heapq.heappush(heap, (c, nei))

        return res
