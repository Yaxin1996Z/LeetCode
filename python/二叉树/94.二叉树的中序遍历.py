"""
94. 二叉树的中序遍历
给定一个二叉树的根节点 root，返回它的中序遍历。
"""

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from tree import TreeNode, build_tree, print_tree_visual
from typing import List, Optional

class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        res = []
        def dfs(node:Optional[TreeNode]):
            if not node:
                return
            dfs(node.left)
            res.append(node.val)
            dfs(node.right)
        dfs(root)
        return res
    

if __name__ == "__main__":
    root = build_tree([1, None, 2, 3])
    print_tree_visual(root)

    solution = Solution()
    print(solution.inorderTraversal(root))