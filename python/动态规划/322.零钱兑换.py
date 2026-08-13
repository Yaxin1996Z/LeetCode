"""
322. 零钱兑换
    给你一个整数数组 coins 表示不同面额的硬币，以及一个整数 amount 表示总金额。
    计算并返回可以凑成总金额所需的最少的硬币个数。
    如果没有任何一种硬币组合能组成总金额，返回 -1。
    每种硬币的数量是无限的。
"""

from typing import List


class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = [amount + 1] * (amount + 1)
        dp[0] = 0
        coins.sort()
        for i in range(amount + 1):
            for c in coins:
                if i - c < 0:
                    continue
                if i - c == 0:
                    dp[i] = 1
                    continue
                dp[i] = min(dp[i], 1 + dp[i - c])
        return -1 if dp[amount] > amount else dp[amount]


if __name__ == "__main__":
    sol = Solution()

    # 测试 1
    r1 = sol.coinChange([1, 2, 5], 11)
    print(f"测试1: {r1}")
    assert r1 == 3, f"期望 3，得到 {r1}"

    # 测试 2
    r2 = sol.coinChange([2], 3)
    print(f"测试2: {r2}")
    assert r2 == -1, f"期望 -1，得到 {r2}"

    # 测试 3
    r3 = sol.coinChange([1], 0)
    print(f"测试3: {r3}")
    assert r3 == 0, f"期望 0，得到 {r3}"

    # 测试 4
    r4 = sol.coinChange([1, 3, 4, 5], 7)
    print(f"测试4: {r4}")
    assert r4 == 2, f"期望 2 (3+4 或 5+1+1... 最少 3+4=2个), 得到 {r4}"

    print("[OK] 所有测试通过！")
