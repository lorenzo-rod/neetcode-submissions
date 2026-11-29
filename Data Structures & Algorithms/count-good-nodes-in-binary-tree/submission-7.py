# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:

        res = 0
        
        def dfs(node, maximum):

            if not node:
                return

            nonlocal res

            res = res + 1 if node.val >= maximum else res
            maximum = max(node.val, maximum)

            dfs(node.left, maximum)
            dfs(node.right, maximum)

        dfs(root, -101)
        return res