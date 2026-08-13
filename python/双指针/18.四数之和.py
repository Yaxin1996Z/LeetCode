"""
18. 四数之和

给你一个由 n 个整数组成的数组 nums，和一个目标值 target。
请你找出所有满足以下条件的四元组 [nums[a], nums[b], nums[c], nums[d]]：

- 0 <= a, b, c, d < n
- a、b、c、d 互不相同
- nums[a] + nums[b] + nums[c] + nums[d] == target

答案中不能包含重复的四元组。

示例：
输入：nums = [1,0,-1,0,-2,2], target = 0
输出：[[-2,-1,1,2],[-2,0,0,2],[-1,0,0,1]]

输入：nums = [2,2,2,2,2], target = 8
输出：[[2,2,2,2]]

约束：
- 1 <= nums.length <= 200
- -10^9 <= nums[i] <= 10^9
- -10^9 <= target <= 10^9
"""
from typing import List


def four_sum(nums: List[int], target: int) -> List[List[int]]:
    n = len(nums)
    if n < 4:
        return []
    nums.sort()
    res = []
    for i in range(n - 3):
        if i > 0 and nums[i] == nums[i - 1]:
            continue
        a = nums[i]
        for j in range(i + 1, n - 2):
            if j > i + 1 and nums[j] == nums[j - 1]:
                continue
            b = nums[j]
            twosum = target - a - b
            left = j + 1
            right = n - 1
            while left < right:
                if nums[left] + nums[right] > twosum:
                    right -= 1
                elif nums[left] + nums[right] < twosum:
                    left += 1
                else:
                    res.append([a, b, nums[left], nums[right]])
                    left += 1
                    right -= 1
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1
    return res


if __name__ == "__main__":
    # 基本测试
    assert sorted(four_sum([1, 0, -1, 0, -2, 2], 0)) == sorted(
        [[-2, -1, 1, 2], [-2, 0, 0, 2], [-1, 0, 0, 1]]
    )
    print("用例 1 通过")

    assert sorted(four_sum([2, 2, 2, 2, 2], 8)) == sorted([[2, 2, 2, 2]])
    print("用例 2 通过")

    # 边界测试
    assert four_sum([], 0) == []
    print("边界测试（空数组）通过")

    # 含负数+重复值
    assert sorted(four_sum([1, -2, -5, -4, -3, 3, 3, 5], 0)) == sorted(
        [[-5, -3, 3, 5], [-4, -2, 1, 5], [-4, -2, 3, 3]]
    )
    print("用例 3 通过")

    assert sorted(four_sum([1, -2, -5, -4, -3, 3, 3, 5], -11)) == sorted(
        [[-5, -4, -3, 1]]
    )
    print("用例 4 通过")

    print("全部测试通过")
