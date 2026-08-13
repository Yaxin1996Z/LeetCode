"""
200. 岛屿数量
给你一个由 '1'（陆地）和 '0'（水）组成的二维网格，请你计算网格中岛屿的数量。
岛屿总是被水包围，并且每座岛屿只能由水平方向和/或竖直方向上相邻的陆地连接形成。
"""

from typing import List

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return 0
        m = len(grid)
        n = len(grid[0])
        res = 0
        
        def dfs(i: int, j: int):
            if i >= m or i < 0 or j >= n or j < 0:
                return
            if grid[i][j] == '0':
                return
            grid[i][j] = '0'
            dfs(i + 1, j)
            dfs(i - 1, j)
            dfs(i, j + 1)
            dfs(i, j - 1)

        for r in range(m):
            for c in range(n):
                if grid[r][c] == '1':
                    res += 1
                    dfs(r, c)
        return res

if __name__ == "__main__":
    solution = Solution()
    grid=[
        ['1','1','0','0','0'],
        ['1','1','0','0','0'],
        ['0','0','1','0','0'],
        ['0','0','0','1','1']]
    print(solution.numIslands(grid))
