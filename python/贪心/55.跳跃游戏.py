"""
55. 跳跃游戏
给你一个非负整数数组 nums，你最初位于数组的第一个下标。
数组中的每个元素代表你在该位置可以跳跃的最大长度。
判断你是否能够到达最后一个下标。

示例 1：
输入：nums = [2,3,1,1,4]
输出：true（可以先跳 1 步到下标 1，再从下标 1 跳 3 步到最后一个）

示例 2：
输入：nums = [3,2,1,0,4]
输出：false（无论如何都会跳到下标 3，但 nums[3]=0 无法继续）

约束：
- 1 <= nums.length <= 10⁴
- 0 <= nums[i] <= 10⁵
"""


def canJump(nums: list[int]) -> bool:
    max_reach = 0
    n = len(nums)
    for i in range(n):
        if i > max_reach:  # 当前位置不可达
            return False
        max_reach = max(max_reach, i + nums[i])  # i + nums[i] -> 从当前位置出发，可到达的最大位置
        if max_reach >= n + 1:
            return True
    return True


if __name__ == "__main__":
    tests = [
        ([2, 3, 1, 1, 4], True),
        ([3, 2, 1, 0, 4], False),
        ([0], True),
        ([1, 0, 1, 0], False),
        ([2, 0, 0], True),
        ([1, 2, 3], True),
    ]

    for nums, expected in tests:
        ret = canJump(nums)
        assert ret == expected, f"nums={nums}, got={ret}, expected={expected}"
        print(f"[OK] {str(nums):16s} => {ret}")
