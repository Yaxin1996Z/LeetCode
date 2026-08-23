"""
47. 全排列 II（Permutations II）

给定一个可包含重复数字的序列 nums，按任意顺序返回所有不重复的全排列。

示例 1：
    输入：nums = [1,1,2]
    输出：[[1,1,2],[1,2,1],[2,1,1]]

示例 2：
    输入：nums = [1,2,3]
    输出：[[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]

提示：
    1 <= nums.length <= 8
    -10 <= nums[i] <= 10
"""

from typing import List


class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        # TODO: 实现
        # 与 46.全排列 的唯一区别：nums 含重复数字，需要去重
        # 解题关键：
        #   1. 先排序，让相同数字相邻
        #   2. 回溯时跳过"同一层已经用过的相同数字"：
        #      if i > 0 and nums[i] == nums[i - 1] and not used[i - 1]: continue
        # 参考同目录 46.全排列.py 的回溯框架
        n = len(nums)
        nums = sorted(nums)
        res = []
        used = [False] * n

        def tracebak(path: List[int]):
            if len(path) == n:
                res.append(path)
                return
            for i in range(n):
                if used[i]:
                    continue
                if i > 0 and nums[i] == nums[i - 1] and not used[i - 1]:
                    continue
                used[i] = True
                tracebak(path + [nums[i]])
                used[i] = False

        tracebak([])
        return res


if __name__ == "__main__":
    sol = Solution()

    # 测试用例 1：含重复数字
    nums1 = [1, 1, 2]
    result1 = sol.permuteUnique(nums1)
    expected1 = [[1, 1, 2], [1, 2, 1], [2, 1, 1]]
    print(f"测试1: {sorted(result1)}")
    assert sorted(result1) == sorted(expected1), f"期望 {expected1}，得到 {result1}"

    # 测试用例 2：无重复数字
    nums2 = [1, 2, 3]
    result2 = sol.permuteUnique(nums2)
    expected2 = [[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]
    print(f"测试2: {sorted(result2)}")
    assert sorted(result2) == sorted(expected2), f"期望 {expected2}，得到 {result2}"

    # 测试用例 3：单个元素
    nums3 = [1]
    result3 = sol.permuteUnique(nums3)
    expected3 = [[1]]
    print(f"测试3: {result3}")
    assert result3 == expected3, f"期望 {expected3}，得到 {result3}"

    # 测试用例 4：全部相同元素
    nums4 = [0, 0]
    result4 = sol.permuteUnique(nums4)
    expected4 = [[0, 0]]
    print(f"测试4: {result4}")
    assert result4 == expected4, f"期望 {expected4}，得到 {result4}"

    print("\n所有测试通过！")
