"""
17. 电话号码的字母组合

给定一个仅包含数字 2-9 的字符串，返回所有它能表示的字母组合。
答案可以按 任意顺序 返回。

给出数字到字母的映射如下（与电话按键相同）。注意 1 不对应任何字母。

    2 -> abc       3 -> def       4 -> ghi       5 -> jkl
    6 -> mno       7 -> pqrs      8 -> tuv       9 -> wxyz

示例 1：
输入：digits = "23"
输出：["ad","ae","af","bd","be","bf","cd","ce","cf"]

示例 2：
输入：digits = ""
输出：[]

示例 3：
输入：digits = "2"
输出：["a","b","c"]

提示：
- 0 <= digits.length <= 4
- digits[i] 是范围 ['2', '9'] 的一个数字

思路提示：
- 回溯（DFS）：每个数字对应一组字母，遍历所有组合
- path 长度 == digits 长度时收获一个结果
- 数字到字母的映射用 dict / list 存储
"""

from typing import List


class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        pmap = {
            "2" : "abc",
            "3" : "def",
            "4" : "ghi",
            "5" : "jkl",
            "6" : "mno",
            "7" : "pqrs",
            "8" : "tuv",
            "9" : "wxyz"
        }
        res = []
        for digit in digits:
            cur_len = len(res)
            if cur_len == 0:
                res = [c for c in pmap[digits[0]]]
                continue
            next = pmap[digit]
            for i in range(1, len(next)):
                for j in range(cur_len):
                    res.append(res[j] + next[i])
            for j in range(cur_len):
                res[j] = res[j] + next[0]
        return res

if __name__ == "__main__":
    sol = Solution()

    # 测试用例 1：标准用例 "23"
    result1 = sol.letterCombinations("23")
    expected1 = ["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"]
    print(f"测试1: {sorted(result1)}")
    assert sorted(result1) == sorted(expected1), f"期望 {expected1}，得到 {result1}"

    # 测试用例 2：空字符串
    result2 = sol.letterCombinations("")
    print(f"测试2（空串）: {result2}（期望: []）")
    assert result2 == [], f"期望 []，得到 {result2}"

    # 测试用例 3：单数字 "2"
    result3 = sol.letterCombinations("2")
    expected3 = ["a", "b", "c"]
    print(f"测试3（单数字）: {sorted(result3)}")
    assert sorted(result3) == sorted(expected3), f"期望 {expected3}，得到 {result3}"

    # 测试用例 4：单数字 "7"（4 个字母）
    result4 = sol.letterCombinations("7")
    expected4 = ["p", "q", "r", "s"]
    print(f"测试4（数字7）: {sorted(result4)}")
    assert sorted(result4) == sorted(expected4), f"期望 {expected4}，得到 {result4}"

    # 测试用例 5：单数字 "9"（4 个字母）
    result5 = sol.letterCombinations("9")
    expected5 = ["w", "x", "y", "z"]
    print(f"测试5（数字9）: {sorted(result5)}")
    assert sorted(result5) == sorted(expected5), f"期望 {expected5}，得到 {result5}"

    # 测试用例 6：两位 "79"（含 4 字母）
    # "7" -> pqrs, "9" -> wxyz -> 4 * 4 = 16 个组合
    result6 = sol.letterCombinations("79")
    expected6 = [
        "pw", "px", "py", "pz",
        "qw", "qx", "qy", "qz",
        "rw", "rx", "ry", "rz",
        "sw", "sx", "sy", "sz",
    ]
    print(f"测试6（\"79\"，长度 {len(result6)}，期望 16）")
    assert len(result6) == 16, f"期望长度 16，得到 {len(result6)}"
    assert sorted(result6) == sorted(expected6), f"组合不匹配"

    # 测试用例 7：三位 "234"
    # 3 * 3 * 3 = 27 个组合
    result7 = sol.letterCombinations("234")
    print(f"测试7（\"234\"，长度 {len(result7)}，期望 27）")
    assert len(result7) == 27, f"期望长度 27，得到 {len(result7)}"

    # 测试用例 8：四位 "2345"（最长边界）
    # 3 * 3 * 3 * 3 = 81 个组合
    result8 = sol.letterCombinations("2345")
    print(f"测试8（\"2345\"，长度 {len(result8)}，期望 81）")
    assert len(result8) == 81, f"期望长度 81，得到 {len(result8)}"

    # 测试用例 9：含 7 和 9 的三位 "279"
    # 3 * 4 * 4 = 48 个组合
    result9 = sol.letterCombinations("279")
    print(f"测试9（\"279\"，长度 {len(result9)}，期望 48）")
    assert len(result9) == 48, f"期望长度 48，得到 {len(result9)}"

    # 测试用例 10：单数字 "5"（jkl）
    result10 = sol.letterCombinations("5")
    expected10 = ["j", "k", "l"]
    print(f"测试10（数字5）: {sorted(result10)}")
    assert sorted(result10) == sorted(expected10), f"期望 {expected10}，得到 {result10}"

    print("\n所有测试通过！")
