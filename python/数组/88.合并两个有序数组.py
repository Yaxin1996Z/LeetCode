"""
88. 合并两个有序数组
    给你两个按非递减顺序排列的整数数组 nums1 和 nums2，
    另有两个整数 m 和 n ，分别表示 nums1 和 nums2 中的元素数目。

    请你合并 nums2 到 nums1 中，使合并后的数组同样按非递减顺序排列。

    注意：最终合并结果应存储在 nums1 中（长度 m+n），
    前 m 个是有效元素，后面 n 个是占位的 0。
    （不要 return，直接修改 nums1）
"""

from typing import List


class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        p2 = n - 1
        p1 = m - 1
        for p in range(m + n - 1, -1, -1):
            if p2 < 0:
                return
            if p1 >= 0 and nums1[p1] > nums2[p2]:
                nums1[p] = nums1[p1]
                p1 -= 1
            else:
                nums1[p] = nums2[p2]
                p2 -= 1

if __name__ == "__main__":
    sol = Solution()

    # 测试1
    nums1 = [1, 2, 3, 0, 0, 0]
    sol.merge(nums1, 3, [2, 5, 6], 3)
    print(f"测试1: {nums1}")
    assert nums1 == [1, 2, 2, 3, 5, 6], f"期望 [1,2,2,3,5,6]，得到 {nums1}"

    # 测试2
    nums1 = [1]
    sol.merge(nums1, 1, [], 0)
    print(f"测试2: {nums1}")
    assert nums1 == [1], f"期望 [1]，得到 {nums1}"

    # 测试3
    nums1 = [0]
    sol.merge(nums1, 0, [1], 1)
    print(f"测试3: {nums1}")
    assert nums1 == [1], f"期望 [1]，得到 {nums1}"

    # 测试4
    nums1 = [4, 5, 6, 0, 0, 0]
    sol.merge(nums1, 3, [1, 2, 3], 3)
    print(f"测试4: {nums1}")
    assert nums1 == [1, 2, 3, 4, 5, 6], f"期望 [1,2,3,4,5,6]，得到 {nums1}"

    print("[OK] 所有测试通过！")
