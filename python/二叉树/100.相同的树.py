"""
100. 相同的树（Same Tree）

给你两棵二叉树的根节点 p 和 q，编写一个函数来检验这两棵树是否相同。
如果两个树在结构上相同，并且节点具有相同的值，则认为它们是相同的。

示例 1：
    输入：p = [1,2,3], q = [1,2,3]
    输出：true

示例 2：
    输入：p = [1,2], q = [1,null,2]
    输出：false

示例 3：
    输入：p = [1,2,1], q = [1,1,2]
    输出：false

提示：
    两棵树上的节点数目都在范围 [0, 100] 内
    -10^4 <= Node.val <= 10^4
"""

from tree import TreeNode, build_tree
from typing import Optional


class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # TODO: 实现
        # 解题关键：
        #   1. 终止条件：
        #      - p 和 q 都为空 → True
        #      - 一个空一个非空 → False
        #      - 值不相等 → False
        #   2. 递归：p.val == q.val 且 左子树相同 且 右子树相同
        if not p:
            return not q
        if not q:
            return not p
        if p.val != q.val:
            return False
        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)


if __name__ == "__main__":
    sol = Solution()

    # 测试用例 1：结构相同且值相同
    p1 = build_tree([1, 2, 3])
    q1 = build_tree([1, 2, 3])
    result1 = sol.isSameTree(p1, q1)
    print(f"测试1: {result1}（期望: True）")
    assert result1 == True, f"期望 True，得到 {result1}"

    # 测试用例 2：结构不同（左 vs 右）
    p2 = build_tree([1, 2])
    q2 = build_tree([1, None, 2])
    result2 = sol.isSameTree(p2, q2)
    print(f"测试2: {result2}（期望: False）")
    assert result2 == False, f"期望 False，得到 {result2}"

    # 测试用例 3：结构相同但值不同
    p3 = build_tree([1, 2, 1])
    q3 = build_tree([1, 1, 2])
    result3 = sol.isSameTree(p3, q3)
    print(f"测试3: {result3}（期望: False）")
    assert result3 == False, f"期望 False，得到 {result3}"

    # 测试用例 4：两棵空树
    p4 = build_tree([])
    q4 = build_tree([])
    result4 = sol.isSameTree(p4, q4)
    print(f"测试4: {result4}（期望: True）")
    assert result4 == True, f"期望 True，得到 {result4}"

    # 测试用例 5：一棵空一棵非空
    p5 = build_tree([1])
    q5 = build_tree([])
    result5 = sol.isSameTree(p5, q5)
    print(f"测试5: {result5}（期望: False）")
    assert result5 == False, f"期望 False，得到 {result5}"

    print("\n所有测试通过！")
