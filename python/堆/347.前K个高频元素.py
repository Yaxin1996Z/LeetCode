"""
347. 前 K 个高频元素
    给你一个整数数组 nums 和一个整数 k，
    请你返回其中出现频率前 k 高的元素。
    你可以按任意顺序返回答案。
"""

from typing import Counter, List
import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = Counter(nums)
        q = []
        for num, c in count.items():
            heapq.heappush(q, (c, num))
            if len(q) > k:
                heapq.heappop(q)
        return [num for _, num in q]


if __name__ == "__main__":
    sol = Solution()

    # 测试1
    r1 = sol.topKFrequent([1, 1, 1, 2, 2, 3], 2)
    r1.sort()
    print(f"测试1: {r1}")
    assert r1 == [1, 2], f"期望 [1,2]，得到 {r1}"

    # 测试2
    r2 = sol.topKFrequent([1], 1)
    print(f"测试2: {r2}")
    assert r2 == [1], f"期望 [1]，得到 {r2}"

    # 测试3：负数
    r3 = sol.topKFrequent([-1, -1, 0, 0, 0, 2], 2)
    r3.sort()
    print(f"测试3: {r3}")
    assert r3 == [-1, 0], f"期望 [-1,0]，得到 {r3}"

    # 测试4：全部相同
    r4 = sol.topKFrequent([1, 1, 1, 1], 1)
    print(f"测试4: {r4}")
    assert r4 == [1], f"期望 [1]，得到 {r4}"

    print("[OK] 所有测试通过！")
