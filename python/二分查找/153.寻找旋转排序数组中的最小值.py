"""
153. 寻找旋转排序数组中的最小值
已知一个长度为 n 的数组，预先按照升序排列，在某个未知的点上进行了旋转。
请找出数组中的最小元素。你必须设计一个时间复杂度为 O(log n) 的算法。
"""

class Solution:
    def findMin(self, nums: List[int]) -> int:
        n = len(nums)
        left = 0
        right = n - 1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] >= nums[0]:
                left = mid +1
            else:
                right = mid - 1
        return nums[0] if left == n else nums[left]
if __name__ == "__main__":
    solution = Solution()
    print(solution.findMin([3,4,5,1,2]))  # 1
    print(solution.findMin([4,5,6,7,0,1,2]))  # 0
    print(solution.findMin([0,1,2,4,5,6,7]))  # 0