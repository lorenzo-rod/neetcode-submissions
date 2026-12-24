from collections import defaultdict
class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        
        graph = defaultdict(list)
        visited = set()

        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)

        def dfs(node, prev):

            visited.add(node)
            
            for nei in graph[node]:
                
                if nei in visited and nei != prev:
                    return False

                if nei not in visited and not dfs(nei, node):
                    return False
            
            return True
        
        return dfs(0, -1) and len(visited) == n
