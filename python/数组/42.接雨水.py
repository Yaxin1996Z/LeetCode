"""
42. 接雨水
给定 n 个非负整数表示每个宽度为 1 的柱子的高度图，计算按此排列的柱子，下雨之后能接多少雨水。
"""

42. 接雨水
给定 n 个非负整数表示每个宽度为 1 的柱子的高度图，计算按此排列的柱子，下雨之后能接多少雨水。
（数组解法）

class Solution:
    def trap(self, height: List[int]) -> int:
        # 时间复杂度 O(n)
        # 空间复杂度 O(n)
        n = len(height)
        pre_max = [0] * n
        pre_max[0] = height[0]
        for i in range(n):
            pre_max[i] = max(pre_max[i - 1], height[i])

        suffix_max = [0] * n
        suffix_max[-1] = height[-1]
        result = 0
        for i in range(n - 2, -1, -1):
            suffix_max[i] = max(suffix_max[i + 1], height[i])

        for i in range(1, n - 1):
            result += min(pre_max[i], suffix_max[i]) - height[i]

        return result

if __name__ == "__main__":
    solution = Solution()
    height = [0,1,0,2,1,0,1,3,2,1,2,1]
    print(solution.trap(height))  # 6

    height = [4,2,0,3,2,5]
    print(solution.trap(height))  # 9