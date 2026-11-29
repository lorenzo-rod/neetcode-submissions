# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        
        res = False

        def dfs(node):
            nonlocal res

            if not node or res:
                return

            nonlocal subRoot

            if not res:
                res = self.isSameTree(node, subRoot)

            dfs(node.left)
            dfs(node.right)

        dfs(root)
        
        return res
    
    def isSameTree(self, p, q):
        if not q and not p:
            return True
        if not q or not p:
            return False
        if q.val != p.val:
            return False
        return self.isSameTree(q.left, p.left) and self.isSameTree(q.right, p.right)

    