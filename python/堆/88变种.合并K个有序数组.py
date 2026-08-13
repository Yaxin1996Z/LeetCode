"""
88. 变种 - 合并 K 个有序数组
    有 N 个有序数组（按升序排列），
    将它们合并成一个新的有序数组。

    进阶：你能用最小堆（heapq）实现 O(N logK) 吗？
"""

from cmath import inf
import heapq
from typing import List


class Solution:
    def merge_k_sorted(self, arrays: List[List[int]]) -> List[int]:
        q = []
        res = []
        for i, arr in enumerate(arrays):
            if arr:
                heapq.heappush(q, (arr[0], i, 0))
        
        while q:
            val, arr_idx, ele_idx = heapq.heappop(q)
            res.append(val)
            if ele_idx + 1 < len(arrays[arr_idx]):
                heapq.heappush(q, (arrays[arr_idx][ele_idx + 1], arr_idx, ele_idx + 1))
        return res


if __name__ == "__main__":
    sol = Solution()

    # 测试1：3个有序数组
    r1 = sol.merge_k_sorted([[1, 3, 5], [2, 4, 6], [0, 7, 8]])
    print(f"测试1: {r1}")
    assert r1 == [0, 1, 2, 3, 4, 5, 6, 7, 8], f"期望 [0,1,2,3,4,5,6,7,8]，得到 {r1}"

    # 测试2：不同长度
    r2 = sol.merge_k_sorted([[1, 10], [2, 5, 9], [3, 8]])
    print(f"测试2: {r2}")
    assert r2 == [1, 2, 3, 5, 8, 9, 10], f"期望 [1,2,3,5,8,9,10]，得到 {r2}"

    # 测试3：单数组
    r3 = sol.merge_k_sorted([[1, 2, 3]])
    print(f"测试3: {r3}")
    assert r3 == [1, 2, 3], f"期望 [1,2,3]，得到 {r3}"

    # 测试4：包含空数组
    r4 = sol.merge_k_sorted([[1], [], [2, 3], []])
    print(f"测试4: {r4}")
    assert r4 == [1, 2, 3], f"期望 [1,2,3]，得到 {r4}"

    # 测试5：K 个单元素数组
    r5 = sol.merge_k_sorted([[5], [3], [1], [4], [2]])
    print(f"测试5: {r5}")
    assert r5 == [1, 2, 3, 4, 5], f"期望 [1,2,3,4,5]，得到 {r5}"

    print("[OK] 所有测试通过！")
