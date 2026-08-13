"""
3. 无重复字符的最长子串
给定一个字符串 s，请你找出其中不含有重复字符的最长子串的长度。
"""

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0
        char_set = set(s[0])
        left = 0
        right = 1
        result = 1
        while right < len(s):
            if s[right] not in char_set:
                char_set.add(s[right])
            else:
                result = max(result, right - left)
                while s[left] != s[right]:
                    char_set.remove(s[left])
                    left += 1
                left += 1
            right += 1
        return result

if __name__ == "__main__":
    solution = Solution()
    print(solution.lengthOfLongestSubstring("abcabcbb"))  # 3
    print(solution.lengthOfLongestSubstring("bbbbb"))  # 1
    print(solution.lengthOfLongestSubstring("pwwkew")) # 3
    print(solution.lengthOfLongestSubstring(""))