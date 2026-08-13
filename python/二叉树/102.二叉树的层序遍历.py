"""
102. 二叉树的层序遍历
    给你二叉树的根节点 root，返回其节点值的层序遍历。
    （即逐层地，从左到右访问所有节点）。
"""

from tree import TreeNode, build_tree, print_tree_visual
from typing import Optional, List
from collections import deque


class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        res = []
        def dfs(node: Optional[TreeNode], level: int):
            if not node:
                return
            if len(res) < level:
                res.append([])            
            res[level - 1].append(node.val)
            dfs(node.left, level + 1)
            dfs(node.right, level + 1)
        dfs(root, 1)
        return res


if __name__ == "__main__":
    sol = Solution()

    # 测试 1：标准二叉树
    root1 = build_tree([3, 9, 20, None, None, 15, 7])
    print_tree_visual(root1)
    r1 = sol.levelOrder(root1)
    print(f"结果: {r1}")
    assert r1 == [[3], [9, 20], [15, 7]]

    # 测试 2：单节点
    r2 = sol.levelOrder(build_tree([1]))
    assert r2 == [[1]]

    # 测试 3：空树
    r3 = sol.levelOrder(None)
    assert r3 == []

    # 测试 4：左斜树
    root4 = build_tree([1, 2, None, 3])
    print_tree_visual(root4)
    r4 = sol.levelOrder(root4)
    assert r4 == [[1], [2], [3]]

    print("✅ 所有测试通过！")
