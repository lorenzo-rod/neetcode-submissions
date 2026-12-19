from collections import deque
import heapq
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        
        cycles = 0

        tasks_c = Counter(tasks)
        data = [freq for freq in tasks_c.values()]
        q = deque()
        heapq.heapify_max(data)

        while data or q:
            cycles += 1

            if not data:
                cycles = q[0][1]
            elif data:
                remaining = heapq.heappop_max(data) - 1
                if remaining != 0:
                    q.append((remaining, cycles + n))
            
            if q and cycles == q[0][1]:
                heapq.heappush_max(data, q.popleft()[0])

        return cycles
