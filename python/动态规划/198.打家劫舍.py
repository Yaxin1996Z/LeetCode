"""
198. 打家劫舍
你是一个专业小偷，计划偷窃沿街的房屋。每间房内都藏有一定的现金，
如果两间相邻的房屋在同一晚上被闯入，系统会自动报警。
给定一个代表每间房屋存放现金金额的非负整数数组，计算你今晚能偷窃到的最大金额。
"""

from typing import List


class Solution:
    def rob(self, nums: List[int]) -> int:
        if not nums:
            return 0
        n = len(nums)
        dp = [0] * (n + 1)
        dp[1] = nums[0]
        for i in range(1, n):
            dp[i + 1] = max(dp[i - 1] + nums[i], dp[i])
        return dp[n]

if __name__ == "__main__":
    sol = Solution()

    # 测试用例 1
    nums1 = [2, 7, 9, 3, 1]
    result1 = sol.rob(nums1)
    print(f"测试1: {result1}（期望: 12）")
    assert result1 == 12, f"期望 12，得到 {result1}"

    # 测试用例 2
    nums2 = [1, 2, 3, 1]
    result2 = sol.rob(nums2)
    print(f"测试2: {result2}（期望: 4）")
    assert result2 == 4, f"期望 4，得到 {result2}"

    # 测试用例 3
    nums3 = [5]
    result3 = sol.rob(nums3)
    print(f"测试3: {result3}（期望: 5）")
    assert result3 == 5, f"期望 5，得到 {result3}"

    # 测试用例 4
    nums4 = []
    result4 = sol.rob(nums4)
    print(f"测试4: {result4}（期望: 0）")
    assert result4 == 0, f"期望 0，得到 {result4}"

    print("\n✅ 所有测试通过！")
