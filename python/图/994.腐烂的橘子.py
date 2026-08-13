"""
994. 腐烂的橘子
给定一个 m x n 的网格 grid，每个单元格可以有三个值之一：
  0 — 空单元格
  1 — 新鲜橘子
  2 — 腐烂橘子

每分钟，腐烂的橘子会将其 4 个方向上相邻的新鲜橘子腐烂。
返回直到网格中没有新鲜橘子为止所需的最小分钟数。
如果不可能全部腐烂，返回 -1。
"""

from typing import List
from collections import deque


class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        fresh = 0
        queue = deque()

        # 统计新鲜橘子数量，并将初始腐烂橘子入队
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    fresh += 1
                elif grid[i][j] == 2:
                    queue.append((i, j))

        # 没有新鲜橘子，直接返回 0
        if fresh == 0:
            return 0

        dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        minutes = -1  # 初始层记为 -1，因为 BFS 第一层扩展时才算第 0 分钟

        # BFS 逐层扩展
        while queue:
            minutes += 1
            for _ in range(len(queue)):
                x, y = queue.popleft()
                for dx, dy in dirs:
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < m and 0 <= ny < n and grid[nx][ny] == 1:
                        grid[nx][ny] = 2
                        fresh -= 1
                        queue.append((nx, ny))

        return minutes if fresh == 0 else -1


if __name__ == "__main__":
    sol = Solution()

    # 测试用例 1
    grid1 = [
        [2, 1, 1],
        [1, 1, 0],
        [0, 1, 1],
    ]
    result1 = sol.orangesRotting(grid1)
    print(f"测试1: {result1}（期望: 4）")
    assert result1 == 4, f"期望 4，得到 {result1}"

    # 测试用例 2 — 无法全部腐烂
    grid2 = [
        [2, 1, 1],
        [0, 1, 1],
        [1, 0, 1],
    ]
    result2 = sol.orangesRotting(grid2)
    print(f"测试2: {result2}（期望: -1）")
    assert result2 == -1, f"期望 -1，得到 {result2}"

    # 测试用例 3 — 没有新鲜橘子
    grid3 = [[0, 2]]
    result3 = sol.orangesRotting(grid3)
    print(f"测试3: {result3}（期望: 0）")
    assert result3 == 0, f"期望 0，得到 {result3}"

    # 测试用例 4 — 单格子新鲜橘子（无法腐烂）
    grid4 = [[1]]
    result4 = sol.orangesRotting(grid4)
    assert result2 == -1, f"期望 -1，得到 {result2}"

    # 测试用例 3 — 没有新鲜橘子
    grid3 = [[0, 2]]
    result3 = sol.orangesRotting(grid3)
    print(f"测试3: {result3}（期望: 0）")
    assert result3 == 0, f"期望 0，得到 {result3}"

    # 测试用例 4 — 单格子新鲜橘子（无法腐烂）
    grid4 = [[1]]
    result4 = sol.orangesRotting(grid4)
    print(f"测试4: {result4}（期望: -1）")
    assert result4 == -1, f"期望 -1，得到 {result4}"

    print("\n所有测试通过！")
