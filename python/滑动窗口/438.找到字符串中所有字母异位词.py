"""
438. 找到字符串中所有字母异位词
给定两个字符串 s 和 p，找到 s 中所有 p 的异位词的子串，返回这些子串的起始索引。
异位词指由相同字母重排列形成的字符串。
"""

from typing import Counter


class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        m = len(s)
        n = len(p)
        left = 0
        res = []
        count_p = Counter(p)
        count_s = Counter()
        for right in range(m):
            count_s[s[right]] += 1
            if right - left + 1 < n:
                continue
            if count_s == count_p:
                res.append(left)
            count_s[s[left]] -= 1
            left += 1
        return res


if __name__ == "__main__":
    solution = Solution()
    print(solution.findAnagrams("cbaebabacd", "abc"))
    print(solution.findAnagrams("abab", "ab"))
