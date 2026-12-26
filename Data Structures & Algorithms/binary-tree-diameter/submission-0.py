# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        def dfs(root):
            if root is None:
                return None, 0, 0
            left, max_l, sum_l = dfs(root.left)
            right, max_r, sum_r = dfs(root.right)
            #return two values? max of single subtree path, and sum of both

            return root, max(max_l, max_r) + 1, max(sum_l, sum_r, max_l + max_r)

        root, max_subtree, max_sum = dfs(root)
        return max(max_subtree - 1, max_sum)