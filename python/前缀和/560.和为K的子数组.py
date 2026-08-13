"""
560. 和为 K 的子数组
给你一个整数数组 nums 和一个整数 k，请你统计并返回该数组中和为 k 的连续子数组的个数。
"""

from collections import defaultdict
from typing import List

class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        n = len(nums)
        res = 0
        prefix_sum = [0] * (n + 1)
        for i, v in enumerate(nums):
            prefix_sum[i + 1] = prefix_sum[i] + v

        cnt = defaultdict(int)
        for sj in prefix_sum:
            res += cnt[sj - k]
            cnt[sj] += 1

        return res

if __name__ == "__main__":
    solution = Solution()
    print(solution.subarraySum([1, 1, 1], 2)) #2
    print(solution.subarraySum([1, 2, 3], 3)) #2
    print(solution.subarraySum([1, -1], 0)) #1
