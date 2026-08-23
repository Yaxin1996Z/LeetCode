"""
4. 寻找两个正序数组的中位数
给定两个大小分别为 m 和 n 的正序（从小到大）数组 nums1 和 nums2。
请你找出并返回这两个正序数组的中位数。要求时间复杂度 O(log (m+n))。
"""

class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        m = len(nums1)
        n = len(nums2) 
        if m < n:
            tmp = nums2
            nums2 = nums1
            nums1 = tmp
        find = 1
        if (m + n) % 2:
            # 奇数个，中位数为 第 (m+n)//2 的位置的数
            find = 1
        else:
            # 偶数个，中位数为 第 (m+n)//2 和 (m+n)//2 + 1的位置的平均数
            find = 2
        left1 = 0
        right1 = m - 1
        left2 = 0
        right2 = n - 1

        mid = (m + n) // 2


if __name__ == "__main__":
    solution = Solution()
    print(solution.findMedianSortedArrays([1,3], [2]))
    print(solution.findMedianSortedArrays([1,2], [3,4]))
