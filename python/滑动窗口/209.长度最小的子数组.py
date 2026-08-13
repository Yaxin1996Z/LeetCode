"""
209. 长度最小的子数组
给定一个含有 n 个正整数的数组 nums 和一个正整数 target。
找出该数组中满足其和 ≥ target 的长度最小的连续子数组，并返回其长度。
"""

class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        n = len(nums)
        left = 0
        res = n + 1
        sum = 0
        for right in range(n):
            sum += nums[right]
            if sum < target:
                continue
            while sum - nums[left] >= target:
                sum -= nums[left]
                left += 1
            res = min(res, right - left + 1)
        return res if res <= n else 0

if __name__ == "__main__":
    solution = Solution()
    print(solution.minSubArrayLen(7, [2,3,1,2,4,3])) # 2
    print(solution.minSubArrayLen(4, [1,4,4])) # 1
    print(solution.minSubArrayLen(11, [1,1,1,1,1,1,1,1])) # 0