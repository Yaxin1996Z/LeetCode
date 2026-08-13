"""
128. 最长连续序列
给定一个未排序的整数数组 nums，找出数字连续的最长序列的长度。
要求 O(n) 时间复杂度。
"""

# 把 nums 中的数都放入一个哈希集合中，这样可以 O(1) 判断数字是否在 nums 中。
# 只关注起点，避免大量重复计算
# 遍历元素的时候，要遍历哈希集合，而不是 nums！

class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        result = 0
        nums_set = set(nums)
        for num in nums_set:
            if num - 1 in nums_set:
                continue
            cur_len = 1
            while num + 1 in nums_set:
                cur_len += 1
                num += 1
            result = max(cur_len, result)
        return result

if __name__ == "__main__":
    solution = Solution()
    print(solution.longestConsecutive([100,4,200,1,3,2]))  # 4
    print(solution.longestConsecutive([0,3,7,2,5,8,4,6,0,1])) # 9
    print(solution.longestConsecutive([1,0,1,2])) # 3
