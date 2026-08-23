"""
77. 组合
给定两个整数 n 和 k，返回范围 [1, n] 中所有可能的 k 个数的组合。
你可以按任何顺序返回答案。

示例 1：
输入：n = 4, k = 2
输出：
[[2,4],
  [3,4],
  [2,3],
  [1,2],
  [1,3],
  [1,4]]

示例 2：
输入：n = 1, k = 1
输出：[[1]]

提示：
1 <= n <= 20
1 <= k <= n
"""

from typing import List


class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        res = []
        def trackback(start: int, path:List[int]):
            if len(path) == k:
                res.append(path)
            for i in range(start, n + 1):
                trackback(i + 1, path + [i])
        trackback(1, [])
        return res



if __name__ == "__main__":
    sol = Solution()

    # 测试用例 1
    n1, k1 = 4, 2
    result1 = sol.combine(n1, k1)
    expected1 = [[1, 2], [1, 3], [1, 4], [2, 3], [2, 4], [3, 4]]
    # 排序后比较（避免顺序影响）
    sorted_result1 = sorted([sorted(c) for c in result1])
    sorted_expected1 = sorted([sorted(c) for c in expected1])
    print(f"测试1 (n=4, k=2): {sorted_result1}（期望: {sorted_expected1}）")
    assert sorted_result1 == sorted_expected1, f"期望 {sorted_expected1}，得到 {sorted_result1}"

    # 测试用例 2 — n=k，只有一种组合
    n2, k2 = 3, 3
    result2 = sol.combine(n2, k2)
    expected2 = [[1, 2, 3]]
    print(f"测试2 (n=3, k=3): {result2}（期望: {expected2}）")
    assert result2 == expected2, f"期望 {expected2}，得到 {result2}"

    # 测试用例 3 — k=1
    n3, k3 = 3, 1
    result3 = sol.combine(n3, k3)
    expected3 = [[1], [2], [3]]
    sorted_result3 = sorted(result3)
    sorted_expected3 = sorted(expected3)
    print(f"测试3 (n=3, k=1): {sorted_result3}（期望: {sorted_expected3}）")
    assert sorted_result3 == sorted_expected3, f"期望 {sorted_expected3}，得到 {sorted_result3}"

    # 测试用例 4 — 边界：n=1, k=1
    n4, k4 = 1, 1
    result4 = sol.combine(n4, k4)
    expected4 = [[1]]
    print(f"测试4 (n=1, k=1): {result4}（期望: {expected4}）")
    assert result4 == expected4, f"期望 {expected4}，得到 {result4}"

    print("\n所有测试通过！")
