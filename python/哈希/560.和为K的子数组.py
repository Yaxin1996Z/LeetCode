"""
560. 和为 K 的子数组
给你一个整数数组 nums 和一个整数 k，请你统计并返回该数组中和为 k 的连续子数组的个数。
（哈希 + 前缀和解法）
"""

from typing import List
from collections import defaultdict

class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        n = len(nums)
        prefix_sum = [0] * (n + 1)

        for i, num in enumerate(nums):
            prefix_sum[i + 1] = prefix_sum[i] + num

        # 哈希
        map = defaultdict(int)
        res = 0
        for num in prefix_sum:
            res += map[num]
            map[num + k] += 1
        return res


if __name__ == "__main__":
    sol = Solution()

    # 测试用例 1
    nums1 = [1, 1, 1]
    k1 = 2
    result1 = sol.subarraySum(nums1, k1)
    print(f"测试1: {result1}（期望: 2）")
    assert result1 == 2, f"期望 2，得到 {result1}"

    # 测试用例 2
    nums2 = [1, 2, 3]
    k2 = 3
    result2 = sol.subarraySum(nums2, k2)
    print(f"测试2: {result2}（期望: 2）")
    assert result2 == 2, f"期望 2，得到 {result2}"

    # 测试用例 3
    nums3 = [-1, -1, 1]
    k3 = 0
    result3 = sol.subarraySum(nums3, k3)
    print(f"测试3: {result3}（期望: 1）")
    assert result3 == 1, f"期望 1，得到 {result3}"

    # 测试用例 4
    nums4 = [1]
    k4 = 0
    result4 = sol.subarraySum(nums4, k4)
    print(f"测试4: {result4}（期望: 0）")
    assert result4 == 0, f"期望 0，得到 {result4}"

    print("\n所有测试通过！")
