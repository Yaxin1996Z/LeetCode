"""
34. 在排序数组中查找元素的第一个和最后一个位置
给你一个按照非递减顺序排列的整数数组 nums，和一个目标值 target。
找出给定目标值在数组中的开始位置和结束位置。如果不存在返回 [-1, -1]。
要求时间复杂度 O(log n)。
"""


def lower_bound(nums: List[int], target: int) -> int: 
    left = 0
    right = len(nums) - 1
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] >= target:
            right -= 1
        else:
            left += 1
    return left


class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        # 寻找左端点
        n = len(nums)
        low = lower_bound(nums, target)
        if low >= n or nums[low] != target:
            return [-1, -1]
        # 右端点
        high = lower_bound(nums, target + 1) -1
        return [low, high]


if __name__ == "__main__":
    solution = Solution()
    nums = [5,7,7,8,8,10]
    print(solution.searchRange(nums, 8)) # [3,4]
    print(solution.searchRange(nums, 6)) # [-1, -1]
    print(solution.searchRange([], 6))


