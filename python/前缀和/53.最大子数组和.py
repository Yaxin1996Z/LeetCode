"""
53. 最大子数组和
给你一个整数数组 nums，请你找出一个具有最大和的连续子数组（子数组最少包含一个元素），
返回其最大和。
"""

from math import inf


class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        pre_min = 0
        res = -inf
        sum = 0
        for num in nums:
            sum += num              # 前缀和
            res = max(res, sum - pre_min) # 前缀和数组 perfix_num[j] - perfix_num[j] 的最大值,也就是当前值减去前面的最小值
            pre_min = min(pre_min, sum)   # 当前num, 前缀和数组的最小值
        return res

if __name__ == "__main__":
    solution = Solution()
    print(solution.maxSubArray([-2,1,-3,4,-1,2,1,-5,4])) # 6
    print(solution.maxSubArray([1]))                     # 1
    print(solution.maxSubArray([5,4,-1,7,8]))            # 23