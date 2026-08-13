"""
101. 对称二叉树
给你一个二叉树的根节点 root，检查它是否轴对称。
"""


101. 对称二叉树
给你一个二叉树的根节点 root，检查它是否轴对称。

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from tree import TreeNode, build_tree, print_tree_visual
from typing import Optional

class Solution:
    def isSymmetric(self, root: Optional[TreeNode]) -> bool:
        def isSymm(root1: Optional[TreeNode], root2: Optional[TreeNode]) -> bool:
            if not root1 and not root2:
                return True
            if not root1 or not root2 or root1.val != root2.val:
                return False
            return isSymm(root1.left, root2.right) and isSymm(root1.right, root2.left)
        return isSymm(root.left, root.right)

if __name__ == "__main__":
    root = build_tree([1, 2, 2, 3, 4, 4, 3])
    print_tree_visual(root)

    solution = Solution()
    print(solution.isSymmetric(root))
