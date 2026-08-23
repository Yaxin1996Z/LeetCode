"""
99. 恢复二叉搜索树（Recover Binary Search Tree）

给你二叉搜索树的根节点 root，该树中的恰好两个节点的值被错误地交换。
请在不改变其结构的情况下，恢复这棵树。

示例 1：
    输入：root = [1,3,null,null,2]
    输出：[3,1,null,null,2]

示例 2：
    输入：root = [3,1,4,null,null,2]
    输出：[2,1,4,null,null,3]

提示：
    树上节点的数目在范围 [2, 1000] 内
    -10^9 <= Node.val <= 10^9

进阶：
    使用 O(n) 空间复杂度的解法很容易实现。
    你能想出一个只使用 O(1) 空间的解决方案吗？
"""

from tree import TreeNode, build_tree, print_tree_visual
from typing import Optional


class Solution:
    def recoverTree(self, root: Optional[TreeNode]) -> None:
        # 实现（就地修改，不返回新树）
        # 解题关键：
        #   1. BST 中序遍历严格递增；交换两个节点后中序会出现逆序对
        #      - 相邻节点交换：只有 1 处逆序
        #      - 非相邻交换：有 2 处逆序
        #   2. 记录第一处逆序的"较大节点"（first）和最后一处逆序的"较小节点"（second），
        #      最后交换二者的 val 即可恢复
        #   3. O(n) 空间：中序遍历（递归/显式栈）记录 prev
        #      进阶 O(1) 空间：Morris 遍历
        self.prev = None  # 前序接点
        self.x = None
        self.y = None
        def dfs(node: Optional[TreeNode]):
            if not node:
                return
            dfs(node.left)
            if self.prev and self.prev.val > node.val:
                self.x = self.prev if not self.x else self.x
                self.y = node
            self.prev = node
            dfs(node.right)

        dfs(root)
        self.x.val, self.y.val = self.y.val, self.x.val

    def recoverTree1(self, root: Optional[TreeNode]) -> None:
        nodes = []
        def dfs(node: Optional[TreeNode]):
            if not node:
                return
            dfs(node.left)
            nodes.append(node)
            dfs(node.right)

        dfs(root)

        x = None
        y = None

        for i in range(len(nodes) - 1):
            if nodes[i].val > nodes[i + 1].val:
                x = nodes[i] if not x else x
                y = nodes[i + 1]
        x.val, y.val = y.val, x.val


def inorder(root: Optional[TreeNode]) -> list:
    """中序遍历，用于验证恢复后的树是 BST（严格递增）"""
    res = []

    def dfs(node: Optional[TreeNode]):
        if not node:
            return
        dfs(node.left)
        res.append(node.val)
        dfs(node.right)

    dfs(root)
    return res


if __name__ == "__main__":
    sol = Solution()

    # 测试用例 1：示例 1（根与左子交换）
    #     1           3
    #    /           /
    #   3     →     1
    #    \           \
    #     2           2
    values1 = [1, 3, None, None, 2]
    root1 = build_tree(values1)
    print("测试1 - 恢复前:")
    print_tree_visual(root1)
    sol.recoverTree(root1)
    result1 = inorder(root1)
    print(f"测试1 - 恢复后中序: {result1}（期望: [1, 2, 3]）")
    assert result1 == [1, 2, 3], f"期望 [1,2,3]，得到 {result1}"

    # 测试用例 2：示例 2（非相邻交换）
    values2 = [3, 1, 4, None, None, 2]
    root2 = build_tree(values2)
    sol.recoverTree(root2)
    result2 = inorder(root2)
    print(f"测试2 - 恢复后中序: {result2}（期望: [1, 2, 3, 4]）")
    assert result2 == [1, 2, 3, 4], f"期望 [1,2,3,4]，得到 {result2}"

    # 测试用例 3：相邻节点交换（只有一处逆序）
    values3 = [2, 3, 1]
    root3 = build_tree(values3)
    sol.recoverTree(root3)
    result3 = inorder(root3)
    print(f"测试3 - 恢复后中序: {result3}（期望: [1, 2, 3]）")
    assert result3 == [1, 2, 3], f"期望 [1,2,3]，得到 {result3}"

    # 测试用例 4：较大树、非相邻交换（两处逆序）
    values4 = [4, 6, 2, 1, 3, 5, 7]
    root4 = build_tree(values4)
    sol.recoverTree(root4)
    result4 = inorder(root4)
    print(f"测试4 - 恢复后中序: {result4}（期望: [1, 2, 3, 4, 5, 6, 7]）")
    assert result4 == [1, 2, 3, 4, 5, 6, 7], f"期望 [1,2,3,4,5,6,7]，得到 {result4}"

    print("\n所有测试通过！")
