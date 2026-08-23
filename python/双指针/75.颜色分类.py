"""
75. 颜色分类
给定一个包含红色、白色和蓝色、共 n 个元素的数组 nums，原地对它们进行排序，
使得相同颜色的元素相邻，并按照红色、白色、蓝色顺序排列。

我们使用整数 0、1 和 2 分别表示红色、白色和蓝色。
必须在不使用库内置的 sort 函数的情况下解决这个问题。

示例 1：
输入：nums = [2,0,2,1,1,0]
输出：[0,0,1,1,2,2]

示例 2：
输入：nums = [2,0,1]
输出：[0,1,2]

提示：
- n == nums.length
- 1 <= n <= 300
- nums[i] 为 0、1 或 2

进阶：一个直观的解决方案是使用计数排序的两趟扫描算法。你能想出一个仅使用常数空间的一趟扫描算法吗？
"""

from typing import List
from collections import Counter

class Solution:
    def sortColors(self, nums: List[int]) -> None:
        # TODO: 实现（荷兰国旗问题：双指针/三指针一趟原地扫描，常数空间）
        p0 = 0             # 下一个0应该放的位置
        p2 = len(nums) - 1 # 下一个2应该放的位置
        i = 0
        while i <= p2:
            if nums[i] == 0:
                nums[p0], nums[i] = nums[i], nums[p0]  # 将0交换到前面
                p0 += 1
                i += 1  # 前进一步
            elif nums[i] == 2:
                nums[p2], nums[i] = nums[i], nums[p2]  # 将2交换到后面
                p2 -= 1  # 不前进，换过去的可能是0，需要再判断一次
            else:
                i += 1

    def sortColors2(self, nums: List[int]) -> None:
        freq = Counter(nums)
        nums0 = freq.get(0, 0)
        nums1 = freq.get(1, 0)
        for i in range(nums0):
            nums[i] = 0
        for i in range(nums0, nums0 + nums1):
            nums[i] = 1
        for i in range(nums0 + nums1, len(nums)):
            nums[i] = 2


if __name__ == "__main__":
    sol = Solution()

    # 测试用例 1
    nums1 = [2, 0, 2, 1, 1, 0]
    sol.sortColors(nums1)
    print(f"测试1: {nums1}（期望: [0, 0, 1, 1, 2, 2]）")
    assert nums1 == [0, 0, 1, 1, 2, 2], f"期望 [0, 0, 1, 1, 2, 2]，得到 {nums1}"

    # 测试用例 2
    nums2 = [2, 0, 1]
    sol.sortColors(nums2)
    print(f"测试2: {nums2}（期望: [0, 1, 2]）")
    assert nums2 == [0, 1, 2], f"期望 [0, 1, 2]，得到 {nums2}"

    # 测试用例 3（单元素）
    nums3 = [0]
    sol.sortColors(nums3)
    print(f"测试3: {nums3}（期望: [0]）")
    assert nums3 == [0], f"期望 [0]，得到 {nums3}"

    # 测试用例 4
    nums4 = [1, 2, 0]
    sol.sortColors(nums4)
    print(f"测试4: {nums4}（期望: [0, 1, 2]）")
    assert nums4 == [0, 1, 2], f"期望 [0, 1, 2]，得到 {nums4}"

    print("[OK] 所有测试通过！")
