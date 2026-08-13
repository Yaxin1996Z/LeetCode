"""
39. 组合总和
给你一个无重复元素的整数数组 candidates 和一个目标整数 target，
找出 candidates 中可以使数字和为目标数 target 的所有不同组合，
并以列表形式返回。candidates 中的同一个数字可以无限制重复被选取。

示例 1：
输入：candidates = [2,3,6,7], target = 7
输出：[[2,2,3],[7]]

示例 2：
输入：candidates = [2,3,5], target = 8
输出：[[2,2,2,2],[2,3,3],[3,5]]

示例 3：
输入：candidates = [2], target = 1
输出：[]

约束：
- 1 <= candidates.length <= 30
- 2 <= candidates[i] <= 40
- candidates 所有元素互不相同
- 1 <= target <= 40
"""


def combinationSum(candidates: list[int], target: int) -> list[list[int]]:
    res = []
    def trackback(start: int, path: list[int], target: int):
        if target < 0:
            return
        if target == 0:
            res.append(path)
            return
        for i in range(start, len(candidates)):
            trackback(i, path + [candidates[i]], target - candidates[i])
    trackback(0, [], target)
    return res


if __name__ == "__main__":
    tests = [
        ([2, 3, 6, 7], 7, [[2, 2, 3], [7]]),
        ([2, 3, 5], 8, [[2, 2, 2, 2], [2, 3, 3], [3, 5]]),
        ([2], 1, []),
        ([1], 2, [[1, 1]]),
    ]

    for candidates, target, expected in tests:
        ret = combinationSum(candidates, target)
        # 排序后比较（避免顺序影响）
        ret_sorted = sorted([sorted(r) for r in ret])
        expected_sorted = sorted([sorted(e) for e in expected])
        assert ret_sorted == expected_sorted, \
            f"candidates={candidates}, target={target}, got={ret}, expected={expected}"
        print(f"[OK] candidates={str(candidates):12s} target={target} => {ret}")
