"""
394. 字符串解码
给定一个经过编码的字符串，返回它解码后的字符串。
编码规则为：k[encoded_string]，表示方括号内部的 encoded_string 正好重复 k 次。
"""

class Solution:
    def decodeString(self, s: str) -> str:
        if not s:
            return s
        if s[0].isalpha():
            return s[0] + self.decodeString(s[1:])
        i = s.find('[')
        times = s[:i]
        balance = 1
        for j in range(i + 1, len(s)):
            if s[j] == '[':
                balance += 1
            elif s[j] == ']':
                balance -= 1
                if balance == 0:
                    return int(times) * self.decodeString(s[i + 1:j]) + self.decodeString(s[j + 1:])

if __name__ == "__main__":
    solution = Solution()
    print(solution.decodeString("3[a]2[bc]"))   # "aaabcbc"
    print(solution.decodeString("3[a2[c]]"))    # "accaccacc"
    print(solution.decodeString("2[abc]3[cd]ef"))   # "abcabccdcdcdef"
    print(solution.decodeString("abc3[cd]xyz"))   # "abccdcdcdxyz"