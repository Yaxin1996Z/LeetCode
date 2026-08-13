"""
238. 除自身以外数组的乘积
给你一个整数数组 nums，返回数组 answer，其中 answer[i] 等于 nums 中除 nums[i] 之外
其余各元素的乘积。不能使用除法，且在 O(n) 时间内完成。
"""

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        answer = [1] * n

        prefix = 1
        for i in range(n):
            answer[i] = prefix
            prefix *= nums[i]

        suffix = 1
        for i in range(n - 1, -1, -1):
            answer[i] *= suffix
            suffix *= nums[i]

        return answer


if __name__ == "__main__":
    solution = Solution()
    print(solution.productExceptSelf([1,2,3,4]))  # [24, 12, 8, 6]
    print(solution.productExceptSelf([-1,1,0,-3,3]))  # [0, 0, 9, 0, 0]