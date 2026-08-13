"""
78. 子集
    给你一个整数数组 nums，数组中的元素互不相同。
    返回该数组所有可能的子集（幂集）。
    不能包含重复的子集。
"""

from typing import List


class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        n = len(nums)
        def backtrack(start: int, path: List[int]) -> None:
            res.append(path.copy())
            for i in range(start, n):
                backtrack(i + 1, path + [nums[i]])
        backtrack(0, [])
        return res


if __name__ == "__main__":
    sol = Solution()

    r1 = sol.subsets([1, 2, 3])
    print(r1)
    r1_sorted = sorted([sorted(x) for x in r1])
    expected1 = sorted([[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]])
    print(f"测试1: {r1_sorted}")
    assert r1_sorted == expected1, f"期望 {expected1}，得到 {r1_sorted}"

    r2 = sol.subsets([0])
    r2_sorted = sorted([sorted(x) for x in r2])
    expected2 = [[], [0]]
    print(f"测试2: {r2_sorted}")
    assert r2_sorted == expected2, f"期望 {expected2}，得到 {r2_sorted}"

    print("[OK] 所有测试通过！")
