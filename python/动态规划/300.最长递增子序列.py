"""
300. 最长递增子序列
    给你一个整数数组 nums，找到其中最长严格递增子序列的长度。

    子序列是由数组派生而来的序列，删除（或不删除）数组中的元素
    而不改变其余元素的顺序。
"""

from typing import List


class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        def first_bigger_index(tail_list: List[int], target):
            i = 0
            j = len(tail_list) - 1
            while(i <= j):
                mid = (i + j) // 2
                if(tail_list[mid] >= target):
                    j = mid - 1
                else:
                    i = mid + 1
            return i

        tail = []
        for num in nums:
            if not tail or num > tail[-1]:
                tail.append(num)
                continue
            to = first_bigger_index(tail, num)
            tail[to] = num
        return len(tail)


if __name__ == "__main__":
    sol = Solution()

    # 测试 1
    r1 = sol.lengthOfLIS([10, 9, 2, 5, 3, 7, 101, 18])
    print(f"测试1: {r1}")
    assert r1 == 4, f"期望 4，得到 {r1}"

    # 测试 2
    r2 = sol.lengthOfLIS([0, 1, 0, 3, 2, 3])
    print(f"测试2: {r2}")
    assert r2 == 4, f"期望 4，得到 {r2}"

    # 测试 3
    r3 = sol.lengthOfLIS([7, 7, 7, 7, 7])
    print(f"测试3: {r3}")
    assert r3 == 1, f"期望 1，得到 {r3}"

    # 测试 4
    r4 = sol.lengthOfLIS([1])
    print(f"测试4: {r4}")
    assert r4 == 1, f"期望 1，得到 {r4}"

    # 测试 5
    r5 = sol.lengthOfLIS([])
    print(f"测试5: {r5}")
    assert r5 == 0, f"期望 0，得到 {r5}"

    print("✅ 所有测试通过！")
