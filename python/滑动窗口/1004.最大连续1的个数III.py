"""
1004. 最大连续1的个数 III
    给定一个二进制数组 nums 和一个整数 k，
    最多可以将 k 个 0 翻转成 1，
    返回最长连续 1 的子数组的长度。
"""

from typing import List


class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        left = 0
        right = 0
        res = 0
        while right < len(nums):
            if nums[right]:   # 1的话右移右指针
                right += 1
                continue
            if k > 0:     # 0的话但是可以翻转，右移右指针
                k -= 1
                right += 1
                continue
            res = max(res, right - left)
            while nums[left] == 1:
                left += 1
            else:
                left += 1
                k += 1
        res = max(res, right - left)
        return res


if __name__ == "__main__":
    sol = Solution()

    # 测试1
    r1 = sol.longestOnes([1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0], 2)
    print(f"测试1: {r1}")
    assert r1 == 6, f"期望 6，得到 {r1}"

    # 测试2
    r2 = sol.longestOnes([0, 0, 1, 1, 0, 0, 1, 1, 1, 0, 1, 1, 0, 0, 0, 1, 1, 1, 1], 3)
    print(f"测试2: {r2}")
    assert r2 == 10, f"期望 10，得到 {r2}"

    # 测试3
    r3 = sol.longestOnes([0, 0, 0, 0], 2)
    print(f"测试3: {r3}")
    assert r3 == 2, f"期望 2，得到 {r3}"

    # 测试4
    r4 = sol.longestOnes([1, 1, 1, 1], 0)
    print(f"测试4: {r4}")
    assert r4 == 4, f"期望 4，得到 {r4}"

    print("[OK] 所有测试通过！")
