# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        res = False
        def dfs(node, c):
            nonlocal res
            if not node:
                return False
            
            if c+node.val == targetSum and not node.left and not node.right:
                return True

            left = False
            if node.left:
                left = dfs(node.left, c+node.val)
            
            right = False
            if node.right:
                right = dfs(node.right, c+node.val)
            
            return left or right
        
        return dfs(root, 0)
        