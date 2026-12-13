from collections import defaultdict
class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        
        graph = defaultdict(list)

        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)
        
        visited = set()

        def dfs(node):

            if node in visited:
                return
            
            visited.add(node)

            for nei in graph[node]:
                dfs(nei)

        res = 0
        
        for node in range(n):
            if node not in visited:
                res += 1
                dfs(node)
        
        return res
