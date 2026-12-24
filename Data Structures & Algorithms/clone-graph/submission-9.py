"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:

        if not node:
            return
        
        clones = {}

        def dfs(node):

            if node in clones:
                return clones[node]

            clone = Node(node.val)
            clones[node] = clone

            for nei in node.neighbors:
                clone.neighbors.append(dfs(nei))
            
            return clone
        
        return dfs(node)
