"""
20. 有效的括号
给定一个只包括 '('、')'、'{'、'}'、'['、']' 的字符串 s，判断字符串是否有效。
有效字符串需满足：左括号必须用相同类型的右括号闭合，左括号必须以正确的顺序闭合。
"""

class Solution:
    def isValid(self, s: str) -> bool:
        map = {
            ')' : '(',
            ']' : '[',
            '}' : '{'
        }
        stack = []
        for c in s:
            if c not in map:
                stack.append(c)
                continue
            if not stack or stack.pop() != map[c]:
                return False
        return not stack

if __name__ == "__main__":
    solution = Solution()
    print(solution.isValid("()"))
    print(solution.isValid("()[]{}"))
    print(solution.isValid("([]){}"))
    print(solution.isValid("([)]"))