"""
739. 每日温度
给定一个整数数组 temperatures，表示每天的温度，返回一个数组 answer，
其中 answer[i] 指对于第 i 天，下一个更高温度出现在几天后。
"""

from typing import List

class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        res = [0] * n
        st = []

        # 方法一：从左到右遍历
        # for i, t in enumerate(temperatures):
        #     while st and temperatures[st[-1]] < t:
        #         j = st.pop()
        #         res[j] = i - j
        #     st.append(i)

        # 方法二:从右到左遍历
        for i in range(n - 1, -1, -1):
            cur_t = temperatures[i]
            while st and cur_t >= temperatures[st[-1]]:
                st.pop()
            if st:
                res[i] = st[-1] - i
            st.append(i)
        return res


if __name__ == "__main__":
    solution = Solution()
    print(solution.dailyTemperatures([73,74,75,71,69,72,76,73])) # [1,1,4,2,1,1,0,0]
    print(solution.dailyTemperatures([30,40,50,60])) # [1,1,1,0]
    print(solution.dailyTemperatures([30,60,90])) # [1,1,0]
