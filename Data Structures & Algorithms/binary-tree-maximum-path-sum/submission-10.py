# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
import math
class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:

        maximum = - math.inf
        
        def dfs(node):

            if not node:
                return 0

            left = max(dfs(node.left), 0)
            right = max(dfs(node.right), 0)

            nonlocal maximum
            maximum = max(left + node.val + right, maximum)

            return node.val + max(left, right)
            

        dfs(root)

        return maximum
