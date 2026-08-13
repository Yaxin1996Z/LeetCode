"""
11. 盛最多水的容器
给定一个长度为 n 的整数数组 height。有 n 条垂线，第 i 条线的两个端点是 (i, 0) 和 (i, height[i])。
找出其中的两条线，使得它们与 x 轴共同构成的容器可以容纳最多的水。
"""

from typing import List


class Solution:
    def maxArea(self, height: List[int]) -> int:
        n = len(height)
        left = 0
        right = n - 1
        maxArea = 0

        while left < right:
            curArea = min(height[left], height[right]) * (right - left)
            maxArea = max(maxArea, curArea)

            if height[left] < height[right]:
                shortH = height[left]
                left += 1
                while height[left] < shortH and left < right:
                    left += 1
            
            else:
                shortH = height[right]
                right -= 1
                while height[right] < shortH and left < right:
                    right -= 1
        return maxArea

if __name__ == "__main__":
    solution = Solution()
    height = [1,8,6,2,5,4,8,3,7]
    print(solution.maxArea(height))  # 49