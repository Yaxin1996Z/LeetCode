"""
42. 接雨水
给定 n 个非负整数表示每个宽度为 1 的柱子的高度图，计算按此排列的柱子，下雨之后能接多少雨水。
"""

# 双指针解法
class Solution:
    def trap(self, height: List[int]) -> int:
        # 时间复杂度 O(n)
        # 空间复杂度 O(1)
        n = len(height)
        pre_max = 0
        suffix_max = 0
        left = 0
        right = n-1

        result = 0
        while left <= right:
            pre_max = max(pre_max, height[left])
            suffix_max = max(suffix_max, height[right])
            if pre_max < suffix_max:
                result += pre_max - height[left]
                left += 1
            else:
                result += suffix_max - height[right]
                right -= 1

        return result

if __name__ == "__main__":
    solution = Solution()
    height = [0,1,0,2,1,0,1,3,2,1,2,1]
    print(solution.trap(height))  # 6

    height = [4,2,0,3,2,5]
    print(solution.trap(height))  # 9