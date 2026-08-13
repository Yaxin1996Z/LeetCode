"""
108. 将有序数组转换为二叉搜索树

给你一个整数数组 nums，其中元素已经按 升序 排列，请你将其转换为一棵 高度平衡 的二叉搜索树。

高度平衡 二叉树是一棵满足「每个节点的左右两个子树的高度差的绝对值不超过 1」的二叉树。

示例 1：
输入：nums = [-10,-3,0,5,9]
输出：[0,-3,9,-10,null,5]
解释：[0,-10,5,null,-3,null,9] 也将被视为正确答案

示例 2：
输入：nums = [1,3]
输出：[3,1]
解释：[3,1] 或 [1,3] 都是正确答案：

提示：
- 1 <= nums.length <= 10^4
- -10^4 <= nums[i] <= 10^4
- nums 按严格递增顺序排列

进阶：你可以设计一个时间复杂度为 O(n) 的算法吗？

思路提示：
- 选中间元素作为根节点（保证左右子树节点数均衡 → 高度平衡）
- 递归处理左半数组 → 左子树
- 递归处理右半数组 → 右子树
- 中间元素选择：mid = (left + right) // 2（左中位数）或 (left + right + 1) // 2（右中位数）
- 都行，关键是递归左右两半

为什么这样能保证高度平衡？
- 每层节点数大致对半 → 树高 = O(log n)
- BST 性质：左子树 < 根 < 右子树 → 由「有序数组 + 取中点」天然满足
"""

from tree import TreeNode, build_tree, print_tree_visual
from typing import Optional, List


class Solution:
    def sortedArrayToBST(self, nums: List[int]) -> Optional[TreeNode]:
        def helper(left: int, right: int):
            if left > right:
                return None
            mid = (left + right) // 2
            root = TreeNode(nums[mid])
            root.left = helper(left, mid - 1)
            root.right = helper(mid + 1, right)
            return root
        return helper(0, len(nums) - 1)

def tree_to_array(root: Optional[TreeNode]) -> List:
    """辅助函数：层序遍历转数组（含 None，用于验证树结构）"""
    if not root:
        return []
    result = []
    queue = [root]
    while queue:
        node = queue.pop(0)
        if node:
            result.append(node.val)
            queue.append(node.left)
            queue.append(node.right)
        else:
            result.append(None)
    # 去除末尾的 None
    while result and result[-1] is None:
        result.pop()
    return result


def get_height(root: Optional[TreeNode]) -> int:
    """辅助函数：计算树的高度（空树高度 = 0）"""
    if not root:
        return 0
    return 1 + max(get_height(root.left), get_height(root.right))


def is_balanced(root: Optional[TreeNode]) -> bool:
    """辅助函数：验证是否是高度平衡树"""
    if not root:
        return True
    left_h = get_height(root.left)
    right_h = get_height(root.right)
    if abs(left_h - right_h) > 1:
        return False
    return is_balanced(root.left) and is_balanced(root.right)


def is_bst(root: Optional[TreeNode]) -> bool:
    """辅助函数：中序遍历验证是否是 BST（应严格递增）"""
    def inorder(node):
        if not node:
            return True
        if not inorder(node.left):
            return False
        vals.append(node.val)
        return inorder(node.right)

    vals = []
    inorder(root)
    for i in range(1, len(vals)):
        if vals[i] <= vals[i - 1]:
            return False
    return True


def validate_bst(root: Optional[TreeNode], expected_nums: List[int]) -> bool:
    """综合验证：BST 性质 + 高度平衡 + 包含所有原数组元素"""
    if not root:
        return False
    # 1. BST 性质
    if not is_bst(root):
        return False
    # 2. 高度平衡
    if not is_balanced(root):
        return False
    # 3. 元素完整（值域范围一致）
    vals = []
    def collect(node):
        if node:
            vals.append(node.val)
            collect(node.left)
            collect(node.right)
    collect(root)
    return sorted(vals) == sorted(expected_nums)


if __name__ == "__main__":
    sol = Solution()

    # 测试用例 1：标准用例 [-10,-3,0,5,9]
    # 期望：任一合法的高度平衡 BST
    print("测试1 - 树结构:")
    nums1 = [-10, -3, 0, 5, 9]
    root1 = sol.sortedArrayToBST(nums1)
    print_tree_visual(root1)
    assert validate_bst(root1, nums1), "测试1 失败：不是合法的高度平衡 BST"
    print("测试1 通过\n")

    # 测试用例 2：示例 2 [1,3]（两元素，根可任选）
    print("测试2 - 树结构:")
    nums2 = [1, 3]
    root2 = sol.sortedArrayToBST(nums2)
    print_tree_visual(root2)
    assert validate_bst(root2, nums2), "测试2 失败"
    print("测试2 通过\n")

    # 测试用例 3：单元素 [5]
    nums3 = [5]
    root3 = sol.sortedArrayToBST(nums3)
    print(f"测试3（单元素）: {[root3.val] if root3 else []}")
    assert root3 is not None and root3.val == 5, "测试3 失败"
    assert root3.left is None and root3.right is None, "测试3 失败"
    print("测试3 通过\n")

    # 测试用例 4：完全对称的偶数长度 [-9, -7, -5, -3]
    print("测试4 - 树结构:")
    nums4 = [-9, -7, -5, -3]
    root4 = sol.sortedArrayToBST(nums4)
    print_tree_visual(root4)
    assert validate_bst(root4, nums4), "测试4 失败"
    print("测试4 通过\n")

    # 测试用例 5：含边界值（接近提示上下限）
    # -10000 ~ 10000 范围
    print("测试5 - 树结构:")
    nums5 = [-10000, 0, 10000]
    root5 = sol.sortedArrayToBST(nums5)
    print_tree_visual(root5)
    assert validate_bst(root5, nums5), "测试5 失败"
    print("测试5 通过\n")

    # 测试用例 6：三元素 [1,2,3]
    print("测试6 - 树结构:")
    nums6 = [1, 2, 3]
    root6 = sol.sortedArrayToBST(nums6)
    print_tree_visual(root6)
    assert validate_bst(root6, nums6), "测试6 失败"
    print("测试6 通过\n")

    # 测试用例 7：完全递增 5 元素 [1,2,3,4,5]
    print("测试7 - 树结构:")
    nums7 = [1, 2, 3, 4, 5]
    root7 = sol.sortedArrayToBST(nums7)
    print_tree_visual(root7)
    assert validate_bst(root7, nums7), "测试7 失败"
    # 验证高度：log2(5) ≈ 2.32，应为 3 层
    h7 = get_height(root7)
    print(f"测试7 树高度: {h7}（期望 ≤ 3）")
    assert h7 <= 3, f"测试7 失败：高度 {h7} 过大"
    print("测试7 通过\n")

    # 测试用例 8：两元素逆序（理论上不存在，原数组严格递增）
    # 这里测试 [1,2] 即可
    nums8 = [1, 2]
    root8 = sol.sortedArrayToBST(nums8)
    assert validate_bst(root8, nums8), "测试8 失败"
    print("测试8（两元素）通过\n")

    # 测试用例 9：8 元素，验证高度平衡
    print("测试9 - 树结构:")
    nums9 = [1, 2, 3, 4, 5, 6, 7, 8]
    root9 = sol.sortedArrayToBST(nums9)
    print_tree_visual(root9)
    assert validate_bst(root9, nums9), "测试9 失败"
    h9 = get_height(root9)
    print(f"测试9 树高度: {h9}（期望 ≤ 4）")
    assert h9 <= 4, f"测试9 失败：高度 {h9} 过大"
    print("测试9 通过\n")

    print("所有测试通过！")
