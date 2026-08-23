"""
213. 打家劫舍 II
你是一个专业的小偷，计划偷窃沿街的房屋，每间房内都藏有一定的现金。
这个地方所有的房屋都围成一圈，这意味着第一个房屋和最后一个房屋是紧挨着的。
同时，相邻的房屋装有相互连通的防盗系统，如果两间相邻的房屋在同一晚上被小偷闯入，系统会自动报警。

给定一个代表每个房屋存放金额的非负整数数组，计算你在不触动警报装置的情况下，今晚能够偷窃到的最高金额。

示例 1：
输入：nums = [2,3,2]
输出：3
解释：你不能先偷窃 1 号房屋（金额 = 2），然后再偷窃 3 号房屋（金额 = 2）, 因为他们是相邻的。

示例 2：
输入：nums = [1,2,3,1]
输出：4
解释：你可以先偷窃 1 号房屋（金额 = 1），然后偷窃 3 号房屋（金额 = 3）。偷窃到的最高金额 = 1 + 3 = 4。

示例 3：
输入：nums = [1,2,3]
输出：3

提示：
- 1 <= nums.length <= 100
- 0 <= nums[i] <= 1000
"""

from typing import List


class Solution:
    def rob(self, nums: List[int]) -> int:
        # TODO: 实现（环形打家劫舍：首尾不能同时偷，可拆成两个线性打家劫舍分别求解）
        n = len(nums)
        if not n:
            return 0
        if n <= 2:
            return max(nums)
        # 不偷最后一个位置的情况，从nums[0:n-1]，最大值是dp[n - 1]
        dp1 = [0] * n
        dp1[1] = nums[0]
        for i in range(1, n - 1):
            dp1[i + 1] = max(dp1[i - 1] + nums[i], dp1[i])

        # 不偷第一个位置的情况，从nums[1]开始计算，最大值是dp[n-1]，倒着看
        dp2 = [0] * n
        dp2[1] = nums[1]
        for i in range(1, n - 1):
            dp2[i + 1] = max(dp2[i - 1] + nums[i + 1], dp2[i])
        return max(dp1[n - 1], dp2[n - 1])

if __name__ == "__main__":
    sol = Solution()

    # 测试用例 1
    nums1 = [2, 3, 2]
    result1 = sol.rob(nums1)
    print(f"测试1: {result1}（期望: 3）")
    assert result1 == 3, f"期望 3，得到 {result1}"

    # 测试用例 2
    nums2 = [1, 2, 3, 1]
    result2 = sol.rob(nums2)
    print(f"测试2: {result2}（期望: 4）")
    assert result2 == 4, f"期望 4，得到 {result2}"

    # 测试用例 3
    nums3 = [1, 2, 3]
    result3 = sol.rob(nums3)
    print(f"测试3: {result3}（期望: 3）")
    assert result3 == 3, f"期望 3，得到 {result3}"

    # 测试用例 4（单个房屋）
    nums4 = [5]
    result4 = sol.rob(nums4)
    print(f"测试4: {result4}（期望: 5）")
    assert result4 == 5, f"期望 5，得到 {result4}"

    print("[OK] 所有测试通过！")
