"""
94. 二叉树的中序遍历
给定一个二叉树的根节点 root，返回它的 中序 遍历。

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
    def inorderTraversal1(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
        return self.inorderTraversal(root.left) + [root.val] + self.inorderTraversal(root.right)

    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        # 非递归解法
        if not root:
            return []
        res = []
        stack = []
        cur = root
        while cur or stack:
            while cur:
                stack.append(cur)
                cur = cur.left
            cur = stack.pop()
            res.append(cur.val)
            cur = cur.right
        return res
    

if __name__ == "__main__":
    root = build_tree([1, None, 2, 3])
    print_tree_visual(root)

    solution = Solution()
    result = solution.inorderTraversal(root)
    print(f"中序遍历: {result}（期望: [1, 3, 2]）")
    assert result == [1, 3, 2], f"期望 [1, 3, 2]，得到 {result}"

    print("[OK] 所有测试通过！")
