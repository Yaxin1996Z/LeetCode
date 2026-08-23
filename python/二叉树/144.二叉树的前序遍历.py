"""
144. 二叉树的前序遍历
给你二叉树的根节点 root，返回它节点值的 前序 遍历。

示例 1：
输入：root = [1,null,2,3]
输出：[1,2,3]

示例 2：
输入：root = []
输出：[]

示例 3：
输入：root = [1]
输出：[1]

提示：
- 树中节点数目在范围 [0, 100] 内
- -100 <= Node.val <= 100

进阶：递归算法很简单，你可以通过迭代算法完成吗？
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
    def preorderTraversal1(self, root: Optional[TreeNode]) -> List[int]:
        # TODO: 实现（递归解法）
        if not root:
            return []
        return [root.val] + self.preorderTraversal(root.left) + self.preorderTraversal(root.right)

    def preorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        # TODO: 实现（非递归：弹出即访问，右先入栈、左后入栈）
        if not root:
            return []
        stack = [root]
        res = []
        while stack:
            node = stack.pop()
            res.append(node.val)
            if node.right:
                stack.append(node.right)
            if node.left:
                stack.append(node.left)
        return res

if __name__ == "__main__":
    root = build_tree([1, None, 2, 3])
    print_tree_visual(root)

    solution = Solution()
    result = solution.preorderTraversal(root)
    print(f"前序遍历: {result}（期望: [1, 2, 3]）")
    assert result == [1, 2, 3], f"期望 [1, 2, 3]，得到 {result}"

    print("[OK] 所有测试通过！")
