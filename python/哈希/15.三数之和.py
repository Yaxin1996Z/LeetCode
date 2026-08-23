"""
15. 三数之和
给你一个整数数组 nums，判断是否存在三元组满足和为 0。
返回所有和为 0 且不重复的三元组。（哈希解法）
"""

from typing import List

class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        result = []
        for i in range(len(nums) - 2):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            indexK = len(nums) - 1
            for j in range(i + 1, len(nums) - 1):
                if j > i + 1 and nums[j] == nums[j - 1]:
                    continue
                findKValue = 0 - nums[i] - nums[j]
                left = j + 1
                while left <= indexK:
                    mid = (left + indexK) // 2
                    if nums[mid] == findKValue:
                        indexK = mid - 1
                        result.append([nums[i], nums[j], nums[mid]])
                        break
                    if nums[mid] < findKValue:
                        left = mid + 1
                    else:
                        indexK = mid - 1
        return result

if __name__ == '__main__':
    solution = Solution()
    print(solution.threeSum([-1, 0, 1, 2, -1, -4]))