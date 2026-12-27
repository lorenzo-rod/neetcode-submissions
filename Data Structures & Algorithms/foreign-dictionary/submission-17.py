from collections import defaultdict
class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        
        graph = {c : [] for w in words for c in w}
        n = len(words)
        in_degree = {c : 0 for w in words for c in w}
        visited = set()
        res = []

        for i in range(n-1):

            j = 0
            n1 = len(words[i])
            n2 = len(words[i+1])

            while j < n1 and j < n2 and words[i][j] == words[i+1][j]:
                j += 1
            
            if j == n1 and j <= n2:
                continue
            elif j == n2 and j < n1:
                return ""
            
            else:
                graph[words[i][j]].append(words[i+1][j])
                in_degree[words[i+1][j]] += 1
        
        def dfs(node):

            if node in visited:
                return
            
            visited.add(node)
            res.append(node)

            for nei in graph[node]:

                in_degree[nei] -= 1
                if in_degree[nei] == 0:
                    dfs(nei)
        
        for node in graph:
            if in_degree[node] == 0:
                dfs(node)

        return "".join(res) if len(res) == len(graph) else ""
