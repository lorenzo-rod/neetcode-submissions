# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        self.idx = 0
        in_idx = {val : i for i, val in enumerate(inorder)}

        def build(l, r):
            if l > r:
                return
            
            val = preorder[self.idx]
            self.idx += 1
            node = TreeNode(val)
            i = in_idx[val]
            node.left = build(l, i-1)
            node.right = build(i+1, r)
            return node
        
        return build(0, len(preorder) - 1)
        
        