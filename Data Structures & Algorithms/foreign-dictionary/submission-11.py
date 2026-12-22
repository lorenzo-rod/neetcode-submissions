from collections import defaultdict
class Solution:
    def foreignDictionary(self, words: List[str]) -> str:

        n = len(words)
        graph = {c : [] for w in words for c in w}
        in_degree = {c : 0 for w in words for c in w}
        visited = set()

        for i in range(n-1):
            n1, n2 = len(words[i]), len(words[i+1])

            j = 0

            while j < n1 and j < n2 and words[i][j] == words[i+1][j]:
                j += 1

            if j < n1 and j < n2:
                graph[words[i][j]].append(words[i+1][j])
                in_degree[words[i+1][j]] += 1
            elif j == n2 and n1 != n2:
                return ""
            
        res = []

        def dfs(node):

            if node in visited:
                return
            
            visited.add(node)
            res.append(node)

            for nei in graph[node]:

                in_degree[nei] -= 1
                if in_degree[nei] == 0:
                    dfs(nei)

        for c in graph:
            if in_degree[c] == 0:
                dfs(c)

        return "".join(res) if len(graph) == len(res) else ""
            
        