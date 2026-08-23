"""
169. 多数元素
给定一个大小为 n 的数组 nums，返回其中的多数元素。多数元素是指在数组中出现次数大于 ⌊n/2⌋ 的元素。

你可以假设数组是非空的，并且给定的数组总是存在多数元素。

示例 1：
输入：nums = [3,2,3]
输出：3

示例 2：
输入：nums = [2,2,1,1,1,2,2]
输出：2

提示：
- n == nums.length
- 1 <= n <= 5 * 10^4
- -10^9 <= nums[i] <= 10^9

进阶：尝试设计时间复杂度为 O(n)、空间复杂度为 O(1) 的算法解决此问题。
"""

from typing import List


class Solution:
    def majorityElement1(self, nums: List[int]) -> int:
        # TODO: 实现（哈希计数，或摩尔投票 Boyer-Moore：抵消法，O(1) 空间）
        count = 0
        candidate = None
        for num in nums:
            if count == 0:
                candidate = num
            count += 1 if candidate == num else -1   # 两数不同则同归于尽
        return candidate

    def majorityElement(self, nums: List[int]) -> int: 
        # 排序，中间值为众数
        return sorted(nums)[len(nums) // 2]


if __name__ == "__main__":
    sol = Solution()

    # 测试用例 1
    nums1 = [3, 2, 3]
    result1 = sol.majorityElement(nums1)
    print(f"测试1: {result1}（期望: 3）")
    assert result1 == 3, f"期望 3，得到 {result1}"

    # 测试用例 2
    nums2 = [2, 2, 1, 1, 1, 2, 2]
    result2 = sol.majorityElement(nums2)
    print(f"测试2: {result2}（期望: 2）")
    assert result2 == 2, f"期望 2，得到 {result2}"

    # 测试用例 3
    nums3 = [6, 5, 5]
    result3 = sol.majorityElement(nums3)
    print(f"测试3: {result3}（期望: 5）")
    assert result3 == 5, f"期望 5，得到 {result3}"

    print("[OK] 所有测试通过！")
