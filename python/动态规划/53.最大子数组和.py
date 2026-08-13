"""
53. 最大子数组和
给你一个整数数组 nums，请你找出一个具有最大和的连续子数组（子数组最少包含一个元素），
返回其最大和。（动态规划解法）
"""

from typing import List
from math import inf

class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        pre_sum = 0
        pre_sum_min = 0

        res = - inf
        for num in nums:
            pre_sum += num
            res = max(res, pre_sum - pre_sum_min)
            pre_sum_min = min(pre_sum_min, pre_sum)
        return res

if __name__ == "__main__":
    sol = Solution()

    # 测试用例 1
    nums1 = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    result1 = sol.maxSubArray(nums1)
    print(f"测试1: {result1}（期望: 6）")
    assert result1 == 6, f"期望 6，得到 {result1}"

    # 测试用例 2
    nums2 = [1]
    result2 = sol.maxSubArray(nums2)
    print(f"测试2: {result2}（期望: 1）")
    assert result2 == 1, f"期望 1，得到 {result2}"

    # 测试用例 3
    nums3 = [5, 4, -1, 7, 8]
    result3 = sol.maxSubArray(nums3)
    print(f"测试3: {result3}（期望: 23）")
    assert result3 == 23, f"期望 23，得到 {result3}"

    # 测试用例 4（全负数）
    nums4 = [-1, -2, -3]
    result4 = sol.maxSubArray(nums4)
    print(f"测试4: {result4}（期望: -1）")
    assert result4 == -1, f"期望 -1，得到 {result4}"

    print("\n所有测试通过！")
