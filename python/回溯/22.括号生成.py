"""
22. 括号生成
数字 n 代表生成括号的对数，请你设计一个函数，用于能够生成所有可能的并且 有效的 括号组合。

示例 1：
输入：n = 3
输出：["((()))","(()())","(())()","()(())","()()()"]

示例 2：
输入：n = 1
输出：["()"]

提示：
- 1 <= n <= 8
"""

from typing import List


class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        # TODO: 实现（回溯/DFS：left 已放 '(' 数、right 已放 ')' 数；
        #       left < n 时可放 '('，right < left 时可放 ')'，left == right == n 时收集）
        res = []
        def tracebak(path, left, right):
            if left == n and right == n:
                res.append(path)
                return
            if left < n:
                tracebak(path + '(', left + 1, right)
            if left > right and right < n:
                tracebak(path + ')', left, right + 1)
        tracebak('(', 1, 0)
        return res


if __name__ == "__main__":
    sol = Solution()

    # 测试用例 1
    n1 = 3
    result1 = sol.generateParenthesis(n1)
    print(f"测试1: {result1}（期望 5 个）")
    assert set(result1) == {"((()))", "(()())", "(())()", "()(())", "()()()"}, f"结果: {result1}"

    # 测试用例 2
    n2 = 1
    result2 = sol.generateParenthesis(n2)
    print(f"测试2: {result2}（期望: ['()']）")
    assert result2 == ["()"], f"期望 ['()']，得到 {result2}"

    # 测试用例 3
    n3 = 2
    result3 = sol.generateParenthesis(n3)
    print(f"测试3: {result3}（期望: ['(())', '()()']）")
    assert set(result3) == {"(())", "()()"}, f"结果: {result3}"

    print("[OK] 所有测试通过！")
