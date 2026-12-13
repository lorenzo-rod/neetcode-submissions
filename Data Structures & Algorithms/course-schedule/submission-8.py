from collections import defaultdict
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        in_degree = defaultdict(int)
        graph = defaultdict(list)
        visited = set()

        for a, b in prerequisites:
            graph[b].append(a)
            in_degree[a] += 1
        
        def dfs(node):

            if node in visited:
                return

            visited.add(node)
            
            for nei in graph[node]:

                in_degree[nei] -= 1
                if in_degree[nei] == 0:
                    dfs(nei)
            
        for node in range(numCourses):

            if in_degree[node] == 0:
                dfs(node)
        
        return len(visited) == numCourses
