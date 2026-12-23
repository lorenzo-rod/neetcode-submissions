from collections import defaultdict, deque
class Solution:
    def jump(self, nums: List[int]) -> int:
        
        graph = defaultdict(list)
        n = len(nums)
        visited = [False] * n

        for i in range(n):
            for j in range(1, nums[i] + 1):
                if i + j < n:
                    graph[i].append(i+j)

        q = deque([(0, 0)])
        visited[0] = True

        while q:
            node, steps = q.popleft()

            if node == n - 1:
                return steps

            for nei in graph[node]:
                if not visited[nei]:
                    visited[nei] = True
                    q.append((nei, steps+1))
