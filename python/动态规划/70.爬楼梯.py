"""
70. 爬楼梯
假设你正在爬楼梯。需要 n 阶你才能到达楼顶。
每次你可以爬 1 或 2 个台阶。你有多少种不同的方法可以爬到楼顶？

示例：
输入：n = 2 → 输出：2（1+1 / 2）
输入：n = 3 → 输出：3（1+1+1 / 1+2 / 2+1）
"""


class Solution:
    def climbStairs(self, n: int) -> int:
        # dp[i] = dp[i-1] + dp[i-2]
        # if n == 1:
        #     return 1
        # dp = [0] * n
        # dp[0] = 1
        # dp[1] = 2
        # for i in range(2, n):
        #     dp[i] = dp[i - 1] + dp[i - 2]
        # return dp[n - 1]

        # 优化空间复杂度
        if n == 1:
            return 1
        pre_pre = 1
        pre = 2
        cur = pre
        for i in range(2, n):
            cur = pre_pre + pre
            pre_pre, pre = pre, cur
        return cur


if __name__ == "__main__":
    sol = Solution()

    # 测试用例
    test_cases = [
        (1, 1),
        (2, 2),
        (3, 3),
        (4, 5),
        (5, 8),
    ]
    for n, expected in test_cases:
        result = sol.climbStairs(n)
        print(f"n={n}: {result}（期望: {expected}）")
        assert result == expected, f"期望 {expected}，得到 {result}"

    print("\n所有测试通过！")
