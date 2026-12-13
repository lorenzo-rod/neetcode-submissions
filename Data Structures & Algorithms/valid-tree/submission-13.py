class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        
        visited = set()

        graph = defaultdict(list)

        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)

        def dfs(node, prev):

            if node in visited:
                return False
            
            visited.add(node)

            for nei in graph[node]:
                if nei != prev and not dfs(nei, node):
                    return False
            
            return True
        
        return dfs(0, -1) and len(visited) == n
