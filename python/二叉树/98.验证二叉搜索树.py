"""
98. 验证二叉搜索树
给你一个二叉树的根节点 root，判断其是否是一个有效的二叉搜索树。

有效二叉搜索树定义：
    - 节点的左子树只包含小于当前节点的数
    - 节点的右子树只包含大于当前节点的数
    - 所有左子树和右子树自身必须也是二叉搜索树
"""

from cmath import inf

from tree import TreeNode, build_tree, print_tree_visual
from typing import Optional


class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True
        
        def isValid(node: Optional[TreeNode], minVal: int, maxVal: int) -> bool:
            if not node:
                return True
            
            if node.val >= minVal or node.val <= maxVal:
                return False

            return isValid(node.left, min(minVal, node.val), maxVal) and \
                   isValid(node.right, minVal, max(maxVal, node.val))
            

        return isValid(root, inf, -inf)

if __name__ == "__main__":
    sol = Solution()

    # 测试用例 1
    #     2
    #    / \
    #   1   3
    values1 = [2, 1, 3]
    root1 = build_tree(values1)
    print("测试1 - 树结构:")
    print_tree_visual(root1)
    result1 = sol.isValidBST(root1)
    print(f"测试1: {result1}（期望: True）")
    assert result1 == True, f"期望 True，得到 {result1}"

    # 测试用例 2
    #     5
    #    / \
    #   1   4
    #      / \
    #     3   6
    values2 = [5, 1, 4, None, None, 3, 6]
    root2 = build_tree(values2)
    print("\n测试2 - 树结构:")
    print_tree_visual(root2)
    result2 = sol.isValidBST(root2)
    print(f"测试2: {result2}（期望: False）")
    assert result2 == False, f"期望 False，得到 {result2}"

    # 测试用例 3 — 单节点
    values3 = [1]
    root3 = build_tree(values3)
    result3 = sol.isValidBST(root3)
    print(f"\n测试3（单节点）: {result3}（期望: True）")
    assert result3 == True, f"期望 True，得到 {result3}"

    # 测试用例 4 — 空树
    result4 = sol.isValidBST(None)
    print(f"测试4（空树）: {result4}（期望: True）")
    assert result4 == True, f"期望 True，得到 {result4}"

    # 测试用例 5 — 边界值陷阱：[5,4,6,null,null,3,7]
    #     5
    #    / \
    #   4   6
    #      / \
    #     3   7   ← 3 < 5 但它在右子树，应返回 False
    values5 = [5, 4, 6, None, None, 3, 7]
    root5 = build_tree(values5)
    print("\n测试5 - 树结构:")
    print_tree_visual(root5)
    result5 = sol.isValidBST(root5)
    print(f"测试5: {result5}（期望: False）")
    assert result5 == False, f"期望 False，得到 {result5}"

    # 测试用例 6 — 完全BST：[3,1,5,0,2,4,6]
    #       3
    #      / \
    #     1   5
    #    / \ / \
    #   0  2 4  6
    values6 = [3, 1, 5, 0, 2, 4, 6]
    root6 = build_tree(values6)
    print("\n测试6 - 树结构:")
    print_tree_visual(root6)
    result6 = sol.isValidBST(root6)
    print(f"测试6: {result6}（期望: True）")
    assert result6 == True, f"期望 True，得到 {result6}"

    print("\n所有测试通过！")
