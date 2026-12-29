from collections import defaultdict
import heapq
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        
        graph = defaultdict(list)
        visited = set()

        for u, v, t in times:
            graph[u].append((t, v))

        heap = [(0, k)]

        while heap:
            t1, u = heapq.heappop(heap)

            if u in visited:
                continue
            
            visited.add(u)

            if len(visited) == n:
                return t1
            
            for t2, v in graph[u]:
                heapq.heappush(heap, (t1 + t2, v))

        return -1
