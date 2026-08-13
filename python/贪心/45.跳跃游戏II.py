"""
45. 跳跃游戏 II
给定一个长度为 n 的整数数组 nums，你最初位于下标 0。
数组中的每个元素代表你在该位置可以跳跃的最大长度。
返回到达 nums[n-1] 的最小跳跃次数。

保证可以到达最后一个位置。

示例：
输入：nums = [2,3,1,1,4] → 输出：2
（从下标0跳1步到下标1，再从下标1跳3步到最后一个）

进阶：尝试 O(n) 时间 + O(1) 空间实现。
"""

from typing import List


class Solution:
    def jump(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 1:
            return 0
        i = 0
        count = 0
        while i < n:
            if i + nums[i] >= n - 1:  # 如果一步能到达终点，一步跳过去
                count += 1
                break
            next_step_index = i + nums[i]  # 下一步跳到哪里
            for k in range(1, nums[i] + 1):
                tmp_next_index = i + k    # 假设下一步跳到这里，贪心取两步能跳最远的距离的下一步
                if tmp_next_index + nums[tmp_next_index] > next_step_index + nums[next_step_index]:
                    next_step_index = tmp_next_index
            count += 1
            i = next_step_index
        return count

if __name__ == "__main__":
    sol = Solution()

    # 测试用例
    test_cases = [
        ([2, 3, 1, 1, 4], 2),
        ([2, 3, 0, 1, 4], 2),
        ([0], 0),
        ([1], 0),
        ([1, 2, 3], 2),
    ]
    for nums, expected in test_cases:
        result = sol.jump(nums)
        print(f"{nums}: {result}（期望: {expected}）")
        assert result == expected, f"期望 {expected}，得到 {result}"

    print("\n所有测试通过！")
