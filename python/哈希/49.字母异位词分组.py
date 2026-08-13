"""
49. 字母异位词分组
给你一个字符串数组，请你将字母异位词组合在一起。
字母异位词是由重新排列源单词的所有字母得到的一个新单词。
"""

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        map = {}
        for str in strs:
            sorted_str = "".join(sorted(str))
            if sorted_str not in map:
                map[sorted_str] = [str]
            else:
                map.get(sorted_str).append(str)
        return list(map.values())

if __name__ == "__main__":
    solution = Solution()
    strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
    print(solution.groupAnagrams(strs))