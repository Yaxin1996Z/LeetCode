"""
4. 寻找两个正序数组的中位数
给定两个大小分别为 m 和 n 的正序（从小到大）数组 nums1 和 nums2。
请你找出并返回这两个正序数组的中位数。（双指针解法）
"""


4. 寻找两个正序数组的中位数
给定两个大小分别为 m 和 n 的正序（从小到大）数组 nums1 和 nums2。
请你找出并返回这两个正序数组的中位数。（双指针解法）

from math import inf


class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        m = len(nums1)
        n = len(nums2)

        if m == 0:
            mid = n // 2
            return float(nums2[mid]) if n % 2 else (nums2[mid] + nums2[mid - 1]) / 2.0
        if n == 0:
            mid = m // 2
            return float(nums1[mid]) if m % 2 else (nums1[mid] + nums1[mid - 1]) / 2.0

        if m > n:
            return self.findMedianSortedArrays(nums2, nums1)

        k = (m + n) // 2     # C1 + C2 = k (一半数字)
        left = 0
        right = m
        while left <= right:
            c1 = (left + right) // 2
            c2 = k - c1
            LMax1 = -inf if c1 == 0 else nums1[c1 - 1]
            RMin1 = inf if c1 == m else nums1[c1]
            LMax2 = -inf if c2 == 0 else nums2[c2 - 1]
            RMin2 = inf if c2 == n else nums2[c2]

            if LMax1 > RMin2:  # c1左移，c2右移
                right = c1 - 1
                continue
            if LMax2 > RMin1: # c1右移，c2左移
                left = c1 + 1
                continue
            break

        if (m + n) % 2:
            return float(min(RMin1, RMin2))
        else:
            return (max(LMax1, LMax2) + min(RMin1, RMin2)) / 2.0


if __name__ == "__main__":
    solution = Solution()
    print(solution.findMedianSortedArrays([1,3], [2]))
    print(solution.findMedianSortedArrays([1,2], [3,4]))
    print(solution.findMedianSortedArrays([], [1]))
    print(solution.findMedianSortedArrays([], [2,3]))