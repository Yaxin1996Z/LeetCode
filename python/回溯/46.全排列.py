"""
46. 全排列
给定一个不含重复数字的数组 nums，返回其所有可能的全排列。
"""

from typing import List


class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        res = []
        used = [False] * n
        def traceback(path: List[int]):
            if len(path) == n:
                res.append(path)
                return
            for i in range(n):
                if used[i]:
                    continue
                used[i] = True
                traceback(path + [nums[i]])
                used[i] = False
        traceback([])
        return res


if __name__ == "__main__":
    sol = Solution()

    # 测试用例 1
    nums1 = [1, 2, 3]
    result1 = sol.permute(nums1)
    expected1 = [[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]
    print(f"测试1: {sorted(result1)}")
    assert sorted(result1) == sorted(expected1), f"期望 {expected1}，得到 {result1}"

    # 测试用例 2
    nums2 = [0, 1]
    result2 = sol.permute(nums2)
    expected2 = [[0,1],[1,0]]
    print(f"测试2: {sorted(result2)}")
    assert sorted(result2) == sorted(expected2), f"期望 {expected2}，得到 {result2}"

    # 测试用例 3
    nums3 = [1]
    result3 = sol.permute(nums3)
    expected3 = [[1]]
    print(f"测试3: {result3}")
    assert result3 == expected3, f"期望 {expected3}，得到 {result3}"

    print("\n所有测试通过！")
