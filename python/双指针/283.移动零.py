"""
283. 移动零
给定一个数组 nums，编写一个函数将所有 0 移动到数组的末尾，同时保持非零元素的相对顺序。
必须在原数组上操作，不能拷贝额外的数组。
"""

class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        left = 0
        right = 0
        while right < n:
            while left < n and nums[left] != 0:
                left += 1
            right = left + 1
            while right < n and nums[right] == 0:
                right += 1
            mov_count = right - left
            for k in range(mov_count):
                if right + k >= n:
                    break
                nums[left + k] = nums[right + k]
                nums[right + k] = 0

if __name__ == "__main__":
    solution = Solution()
    nums = [0,1,0,3,12]
    solution.moveZeroes(nums)
    print(nums)