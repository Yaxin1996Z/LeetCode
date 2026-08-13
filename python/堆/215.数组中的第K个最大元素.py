"""
215. 数组中的第 K 个最大元素
给定整数数组 nums 和整数 k，请返回数组中第 k 个最大的元素。
必须设计并实现时间复杂度为 O(n) 的算法。
"""

from typing import List
import heapq

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heap = []
        for num in nums:
            heapq.heappush(heap, num)
            if len(heap) > k:
                heapq.heappop(heap)
        return heap[0]


if __name__ == "__main__":
    sol = Solution()

    # 测试用例 1
    nums1 = [3, 2, 1, 5, 6, 4]
    k1 = 2
    result1 = sol.findKthLargest(nums1, k1)
    print(f"测试1: {result1}（期望: 5）")
    assert result1 == 5, f"期望 5，得到 {result1}"

    # 测试用例 2
    nums2 = [3, 2, 3, 1, 2, 4, 5, 5, 6]
    k2 = 4
    result2 = sol.findKthLargest(nums2, k2)
    print(f"测试2: {result2}（期望: 4）")
    assert result2 == 4, f"期望 4，得到 {result2}"

    # 测试用例 3
    nums3 = [1]
    k3 = 1
    result3 = sol.findKthLargest(nums3, k3)
    print(f"测试3: {result3}（期望: 1）")
    assert result3 == 1, f"期望 1，得到 {result3}"

    # 测试用例 4
    nums4 = [7, 7, 7, 7]
    k4 = 2
    result4 = sol.findKthLargest(nums4, k4)
    print(f"测试4: {result4}（期望: 7）")
    assert result4 == 7, f"期望 7，得到 {result4}"

    print("\n所有测试通过！")