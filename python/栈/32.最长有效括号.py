"""
32. 最长有效括号
给你一个只包含 '(' 和 ')' 的字符串，找出最长有效（格式正确且连续）括号子串的长度。

示例 1：
输入：s = "(()"
输出：2
解释：最长有效括号子串是 "()"

示例 2：
输入：s = ")()())"
输出：4
解释：最长有效括号子串是 "()()"

示例 3：
输入：s = ""
输出：0

提示：
- 0 <= s.length <= 3 * 10^4
- s[i] 为 '(' 或 ')'
"""


class Solution:
    def longestValidParentheses(self, s: str) -> int:
        # TODO: 实现（栈：先压入 -1 哨兵，遇 ')' 弹出并更新最大长度；或动态规划）
        n = len(s)
        stack = [-1]
        res = 0
        for i in range(n):
            if s[i] == '(':
                stack.append(i)
                continue
            stack.pop()
            if stack:
                res = max(i - stack[-1], res)
            else:
                stack.append(i)
        return res

if __name__ == "__main__":
    sol = Solution()

    # 测试用例 1
    s1 = "(()"
    result1 = sol.longestValidParentheses(s1)
    print(f"测试1: {result1}（期望: 2）")
    assert result1 == 2, f"期望 2，得到 {result1}"

    # 测试用例 2
    s2 = ")()())"
    result2 = sol.longestValidParentheses(s2)
    print(f"测试2: {result2}（期望: 4）")
    assert result2 == 4, f"期望 4，得到 {result2}"

    # 测试用例 3（空串）
    s3 = ""
    result3 = sol.longestValidParentheses(s3)
    print(f"测试3: {result3}（期望: 0）")
    assert result3 == 0, f"期望 0，得到 {result3}"

    # 测试用例 4（完全匹配）
    s4 = "()(())"
    result4 = sol.longestValidParentheses(s4)
    print(f"测试4: {result4}（期望: 6）")
    assert result4 == 6, f"期望 6，得到 {result4}"

    # 测试用例 5（左右括号分开计数：正向扫描左右不平衡，需反向扫描兜住）
    s5 = "()(()"
    result5 = sol.longestValidParentheses(s5)
    print(f"测试5: {result5}（期望: 2）")
    assert result5 == 2, f"期望 2，得到 {result5}"

    print("[OK] 所有测试通过！")
