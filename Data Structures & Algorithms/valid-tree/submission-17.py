from collections import defaultdict
class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        
        visited = set()

        def dfs(node, prev):

            if node in visited:
                return False
            
            visited.add(node)

            for nei in graph[node]:
                if nei != prev:
                    if not dfs(nei, node):
                        return False
            
            return True
        
        graph = defaultdict(list)

        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)
        
        return dfs(0, -1) and len(visited) == n
        