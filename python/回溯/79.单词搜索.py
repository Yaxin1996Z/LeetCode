"""
79. 单词搜索
给定一个 m x n 二维字符网格 board 和一个字符串单词 word。
如果 word 存在于网格中，返回 true；否则，返回 false。

单词必须按照字母顺序，通过相邻的单元格内的字母构成，
其中"相邻"单元格是那些水平相邻或垂直相邻的单元格。同一个单元格内的字母不允许被重复使用。

示例 1：
输入：board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], word = "ABCCED"
输出：true

示例 2：
输入：board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], word = "SEE"
输出：true

示例 3：
输入：board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], word = "ABCB"
输出：false

提示：
- m == board.length
- n = board[i].length
- 1 <= m, n <= 6
- 1 <= word.length <= 15
- board 和 word 仅由大小写英文字母组成

进阶：你可以使用搜索剪枝的技术来优化解决方案，使其在 board 更大的情况下可以更快解决问题？
"""

from typing import List
from collections import Counter

class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        # TODO: 实现（回溯 DFS：每个格子作为起点，沿上下左右搜索；
        #       用 visited 标记/原地置空防止重复使用，回溯时恢复现场）
        
        cnt = Counter(ch for row in board for ch in row)
        cntw = Counter(word)

        # 如果board中，字符不够word的字符，剪枝
        if cntw - cnt:
            return False

        # 如果word首字符比尾字符在board中的数量多，倒着来遍历，减少搜索
        if cnt[word[0]] > cnt[word[-1]]:
            word = word[::-1]

        m = len(board)
        if not m:
            return False
        n = len(board[0])

        visited = [[False] * n for _ in range(m)]
        dirs = [[-1, 0], [1, 0], [0, 1], [0, -1]]
        def tracebak(pos: int, i: int, j: int):
            # 超出边界 or 已遍历 or 符号不一致
            if i < 0 or j < 0 or i >= m or j >= n or \
                visited[i][j] or \
                board[i][j] != word[pos]:
                return False

            if pos == len(word) - 1:
                return True
            
            visited[i][j] = True
            for dx, dy in dirs:
                if tracebak(pos + 1, i + dx, j + dy):
                    return True
            visited[i][j] = False

        for i in range(m):
            for j in range(n):
                if tracebak(0, i, j):
                    return True
        return False

if __name__ == "__main__":
    sol = Solution()

    board = [["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]]

    # 测试用例 1
    result1 = sol.exist(board, "ABCCED")
    print(f"测试1: {result1}（期望: True）")
    assert result1 is True, f"期望 True，得到 {result1}"

    # 测试用例 2
    result2 = sol.exist(board, "SEE")
    print(f"测试2: {result2}（期望: True）")
    assert result2 is True, f"期望 True，得到 {result2}"

    # 测试用例 3（路径会绕回已用格子，应为 False）
    result3 = sol.exist(board, "ABCB")
    print(f"测试3: {result3}（期望: False）")
    assert result3 is False, f"期望 False，得到 {result3}"

    # 测试用例 4（单格匹配）
    result4 = sol.exist([["a"]], "a")
    print(f"测试4: {result4}（期望: True）")
    assert result4 is True, f"期望 True，得到 {result4}"

    print("[OK] 所有测试通过！")
