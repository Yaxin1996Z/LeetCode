"""
226. 翻转二叉树
给你一棵二叉树的根节点 root，翻转这棵二叉树，并返回其根节点。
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
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return root
        root.left, root.right = root.right, root.left
        self.invertTree(root.left)
        self.invertTree(root.right)
        return root

if __name__ == "__main__":
    root = build_tree([4, 2, 7, 1, 3, 6, 9])
    print_tree_visual(root)

    solution = Solution()
    print_tree_visual(solution.invertTree(root))