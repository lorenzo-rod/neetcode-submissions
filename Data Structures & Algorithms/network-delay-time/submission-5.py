from collections import defaultdict
import heapq
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        
        graph = defaultdict(list)

        for u, v, t in times:
            graph[u].append((t, v))

        heap = [(0, k)]
        visited = {}
        maximum = 0

        while heap:
            weight, node = heapq.heappop(heap)

            if node in visited:
                continue

            visited[node] = weight
            maximum = weight

            for w, nei in graph[node]:

                if nei not in visited:
                    heapq.heappush(heap, (weight + w, nei))

        return maximum if len(visited) == n else -1
