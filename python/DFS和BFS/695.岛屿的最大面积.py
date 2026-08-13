"""
695. 岛屿的最大面积
给你一个大小为 m x n 的二进制矩阵 grid。
岛屿是由一些相邻的 1（代表土地）构成的组合，相邻要求两个 1 必须在水平或者竖直方向上相邻。
求岛屿的最大面积。如果没有岛屿，返回 0。
"""

from typing import List


class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        res = 0

        def area(i: int, j: int):
            if i < 0 or j < 0 or i >= rows or j >= cols:
                return 0
            if grid[i][j] == 0:
                return 0
            grid[i][j] = 0
            return 1 + area(i + 1, j) + area(i - 1, j) + area(i, j + 1) + area(i, j - 1)

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    res = max(res, area(r, c))

        return res


if __name__ == "__main__":
    sol = Solution()

    # 测试用例 0（LeetCode 示例）
    grid0 = [
        [0,0,1,0,0,0,0,1,0,0,0,0,0],
        [0,0,0,0,0,0,0,1,1,1,0,0,0],
        [0,1,1,0,1,0,0,0,0,0,0,0,0],
        [0,1,0,0,1,1,0,0,1,0,1,0,0],
        [0,1,0,0,1,1,0,0,1,1,1,0,0],
        [0,0,0,0,0,0,0,0,0,0,1,0,0],
        [0,0,0,0,0,0,0,1,1,1,0,0,0],
        [0,0,0,0,0,0,0,1,1,0,0,0,0],
    ]
    result0 = sol.maxAreaOfIsland(grid0)
    print(f"测试0: {result0}（期望: 6）")
    assert result0 == 6, f"期望 6，得到 {result0}"

    # 测试用例 1
    grid1 = [
        [1, 1, 0, 0, 0],
        [1, 1, 0, 0, 0],
        [0, 0, 1, 0, 0],
        [0, 0, 0, 1, 1],
    ]
    result1 = sol.maxAreaOfIsland(grid1)
    print(f"测试1: {result1}（期望: 4）")
    assert result1 == 4, f"期望 4，得到 {result1}"

    # 测试用例 2
    grid2 = [
        [1, 1, 1],
        [0, 1, 0],
        [1, 1, 1],
    ]
    result2 = sol.maxAreaOfIsland(grid2)
    print(f"测试2: {result2}（期望: 7）")
    assert result2 == 7, f"期望 7，得到 {result2}"

    # 测试用例 3（全是水）
    grid3 = [
        [0, 0, 0],
        [0, 0, 0],
    ]
    result3 = sol.maxAreaOfIsland(grid3)
    print(f"测试3: {result3}（期望: 0）")
    assert result3 == 0, f"期望 0，得到 {result3}"

    print("\n✅ 所有测试通过！")
