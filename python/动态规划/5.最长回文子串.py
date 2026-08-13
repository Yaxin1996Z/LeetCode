"""
5. 最长回文子串
给你一个字符串 s，找到 s 中最长的回文子串。

示例 1：
输入：s = "babad"
输出："bab" 或 "aba"

示例 2：
输入：s = "cbbd"
输出："bb"

约束：
- 1 <= s.length <= 1000
- s 仅由数字和英文字母组成
"""


def longestPalindrome(s: str) -> str:
    # 方法一：比较蠢
    # n = len(s)
    # def expand_from_center(i: int):
    #     tmp_max1, tmp_max2 = 1, 1
    #     sub1, sub2 = "", ""
    #     for k in range(1, min(i, n - i - 1) + 1):
    #         if s[i - k] == s[i + k]:
    #             tmp_max1 = 2 * k + 1
    #             sub1 = s[i - k:i + k + 1]
    #         else:
    #             break
    #     if i < n - 1 and s[i] == s[i + 1]:
    #         tmp_max2 = 2
    #         sub2 = s[i:i + 2]
    #         for k in range(1, min(i, n - i - 2) + 1):
    #             if s[i - k] == s[i + 1 + k]:
    #                 tmp_max2 = 2 * (k + 1)
    #                 sub2 = s[i - k:i + k + 2]
    #             else:
    #                 break
    #     return (tmp_max1, sub1) if tmp_max1 > tmp_max2 else (tmp_max2, sub2)
    # max_len = 1
    # sub = s[0]
    # for i in range(n):
    #     tmp_max, tmp_sub = expand_from_center(i)
    #     if tmp_max > max_len:
    #         max_len = tmp_max
    #         sub = tmp_sub
    # return sub

    # 方法2：动态规划
    # dp[i][j] 表示：子串 s[i..j] 是否为回文子串，这里子串 s[i..j] 定义为左闭右闭区间，即可以取到 s[i] 和 s[j]。
    # dp[i][j] = (s[i] == s[j]) and dp[i + 1][j - 1]
    n = len(s)
    dp = [[False] * n for _ in range(n)]
    max_len = 1
    begin = 0
    for j in range(n):
        for i in range(j):
            if s[i] != s[j]:
                continue
            if j - i > 2 and not dp[i + 1][j - 1]:
                continue
            dp[i][j] = True
            if j - i + 1 > max_len:
                max_len = j - i + 1
                begin = i
    return s[begin : begin+max_len]

if __name__ == "__main__":
    # 简单测试
    tests = [
        ("abbcccba", {"bcccb"}),
        ("babad", {"bab", "aba"}),  # 两者皆可
        ("cbbd", {"bb"}),
        ("a", {"a"}),
        ("ac", {"a", "c"}),  # 单个字符都是回文
        ("racecar", {"racecar"}),
        ("abccba", {"abccba"}),
    ]

    for s, expected_set in tests:
        ret = longestPalindrome(s)
        assert ret in expected_set, f"s={s}, got={ret}, expected in {expected_set}"
        print(f"[OK] {s:12s} => {ret}")
