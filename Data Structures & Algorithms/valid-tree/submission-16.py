from collections import defaultdict
class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        
        if len(edges) != n - 1:
            return False
        
        visited = set()

        def dfs(node):

            if node in visited:
                return
            
            visited.add(node)

            for nei in graph[node]:
                dfs(nei)
        
        graph = defaultdict(list)

        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)
        
        dfs(0)
        return len(visited) == n
        