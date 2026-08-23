"""
763. 划分字母区间
给你一个字符串 s。我们要把这个字符串划分为尽可能多的片段，同一字母最多出现在一个片段中。
注意，划分结果需要满足：将所有划分结果按顺序连接，得到的字符串仍然是 s。
返回一个表示每个字符串片段的长度的列表。

示例 1：
输入：s = "ababcbacadefegdehijhklij"
输出：[9,7,8]
解释：划分结果为 "ababcbaca"、"defegde"、"hijhklij"。
每个字母最多出现在一个片段中。像 "ababcbacadefegde"、"hijhklij" 这样的划分是错误的，因为划分的片段数较少。

示例 2：
输入：s = "eccbbbbdec"
输出：[10]

提示：
- 1 <= s.length <= 500
- s 仅由小写英文字母组成
"""

from typing import List


class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        # TODO: 实现（贪心：先记录每个字符最后一次出现的下标；
        #       再遍历，维护当前片段右边界 last（片段内字符最后出现的最大位置），i == last 时切分）
        pass


if __name__ == "__main__":
    sol = Solution()

    # 测试用例 1
    s1 = "ababcbacadefegdehijhklij"
    result1 = sol.partitionLabels(s1)
    print(f"测试1: {result1}（期望: [9, 7, 8]）")
    assert result1 == [9, 7, 8], f"期望 [9, 7, 8]，得到 {result1}"

    # 测试用例 2（所有字母交叉，只能分成一段）
    s2 = "eccbbbbdec"
    result2 = sol.partitionLabels(s2)
    print(f"测试2: {result2}（期望: [10]）")
    assert result2 == [10], f"期望 [10]，得到 {result2}"

    # 测试用例 3（单字符）
    s3 = "a"
    result3 = sol.partitionLabels(s3)
    print(f"测试3: {result3}（期望: [1]）")
    assert result3 == [1], f"期望 [1]，得到 {result3}"

    # 测试用例 4（首字符独立成段，其余纠缠成一段）
    s4 = "caedbdedda"
    result4 = sol.partitionLabels(s4)
    print(f"测试4: {result4}（期望: [1, 9]）")
    assert result4 == [1, 9], f"期望 [1, 9]，得到 {result4}"

    print("[OK] 所有测试通过！")
