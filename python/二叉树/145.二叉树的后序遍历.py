"""
145. 二叉树的后序遍历
给你一棵二叉树的根节点 root，返回其节点值的 后序 遍历。

示例 1：
输入：root = [1,null,2,3]
输出：[3,2,1]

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
    def postorderTraversal1(self, root: Optional[TreeNode]) -> List[int]:
        # TODO: 实现（递归）
        if not root:
            return []
        return self.postorderTraversal(root.left) + self.postorderTraversal(root.right) + [root.val]


    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        # TODO: 实现（非递归：逆向前序（根→右→左）再反转）
        if not root:
            return []
        res = []
        stack = [root]
        while stack:
            node = stack.pop()
            res.append(node.val)
            if node.left:
                stack.append(node.left)
            if node.right:
                stack.append(node.right)
        res.reverse()
        return res

if __name__ == "__main__":
    root = build_tree([1, None, 2, 3])
    print_tree_visual(root)

    solution = Solution()
    result = solution.postorderTraversal(root)
    print(f"后序遍历: {result}（期望: [3, 2, 1]）")
    assert result == [3, 2, 1], f"期望 [3, 2, 1]，得到 {result}"

    print("[OK] 所有测试通过！")
