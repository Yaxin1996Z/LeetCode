"""
41. 缺失的第一个正数
给你一个未排序的整数数组 nums，请你找出其中没有出现的最小的正整数。
要求 O(n) 时间和 O(1) 空间。
"""

class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        n = len(nums)
        for i in range(n):
            while nums[i] > 0 and nums[i] <= n and nums[i] != nums[nums[i]-1]:
                nums[i], nums[nums[i] - 1] = nums[nums[i] - 1], nums[i]

        for i in range(len(nums)):
            if nums[i] != i + 1:
                return i + 1

        return n + 1

if __name__ == "__main__":
    solution = Solution()
    print(solution.firstMissingPositive([1,2,0])) # 3
    print(solution.firstMissingPositive([3,4,-1,1])) # 2
    print(solution.firstMissingPositive([7,8,9,11,12])) # 1
    print(solution.firstMissingPositive([1,1])) # 2