"""
33. 搜索旋转排序数组
整数数组 nums 按升序排列，在某个未知的点上进行了旋转。
给定一个目标值 target，如果 target 在数组中返回下标，否则返回 -1。
要求时间复杂度 O(log n)。
"""

class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n = len(nums)
        left = 0
        right = n - 1
        # 先找到旋转的位置
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] < nums[0]:
                right = mid - 1
            else:
                left = mid + 1

        # 根据目标的位置确定二分查找的头尾
        if target >= nums[0]:
            left = 0
        else:
            right = n - 1

        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            if nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return -1


if __name__ == "__main__":
    solution = Solution()
    nums = [4,5,6,7,0,1,2]
    print(solution.search(nums, 0))  # 4
    print(solution.search(nums, 3))  # -1