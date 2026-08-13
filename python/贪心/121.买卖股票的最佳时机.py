"""
121. 买卖股票的最佳时机
给定一个数组 prices，prices[i] 表示某支股票第 i 天的价格。
你只能选择某一天买入，并在未来某一天卖出，求能获得的最大利润。
如果不能获得任何利润，返回 0。

示例 1：
输入：prices = [7,1,5,3,6,4]
输出：5（第2天买入1，第5天卖出6，利润=5）

示例 2：
输入：prices = [7,6,4,3,1]
输出：0（无法获利）

约束：
- 1 <= prices.length <= 10⁵
- 0 <= prices[i] <= 10⁴
"""

def maxProfit(prices: list[int]) -> int:
    # 方法一：常规
    # n = len(prices)
    # profit = 0
    # for i, price in enumerate(prices):
    #     tmp_max = price
    #     for j in range(i + 1, n):
    #         tmp_max = max(tmp_max, prices[j])
    #     profit = max(profit, tmp_max - price)
    # return profit

    # 方法二：DP 
    # n = len(prices)
    # if not n: 
    #     return 0
    
    # dp_min = [0] * n  # 表示前i个数的最小值
    # dp_min[0] = prices[0]
    # res = 0

    # for i in range(1, n):
    #     dp_min[i] = min(dp_min[i - 1], prices[i])
    #     res = max(prices[i] - dp_min[i - 1], res)
    # return res

    # 方法三：优化空间复杂度 
    n = len(prices)
    if not n: 
        return 0
    
    pre_min = prices[0]  # 前面的最小值
    res = 0

    for i in range(1, n):
        res = max(prices[i] - pre_min, res)
        pre_min = min(pre_min, prices[i])
    return res


if __name__ == "__main__":
    tests = [
        ([7, 1, 5, 3, 6, 4], 5),
        ([7, 6, 4, 3, 1], 0),
        ([1, 2], 1),
        ([2, 1], 0),
        ([1], 0),
        ([3, 3, 3, 3], 0),
    ]

    for prices, expected in tests:
        ret = maxProfit(prices)
        assert ret == expected, f"prices={prices}, got={ret}, expected={expected}"
        print(f"[OK] {str(prices):20s} => {ret}")
