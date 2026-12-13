class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        
        parent = {}
        rank = {}
        for i in range(1, len(edges) + 1):
            parent[i] = i
            rank[i] = 0
        
        def find(p):

            p = parent[p]

            while p != parent[p]:
                parent[p] = parent[parent[p]]
                p = parent[p]
            
            return p
        
        def union(p1, p2):

            p1, p2 = find(p1), find(p2)

            if p1 == p2:
                return False
            
            if rank[p1] > rank[p2]:
                parent[p2] = p1
            elif rank[p2] > rank[p1]:
                parent[p1] = p2
            else:
                parent[p2] = p1
                rank[p1] += 1
            
            return True

        for a, b in edges:
            if not union(a, b):
                return [a, b]
                