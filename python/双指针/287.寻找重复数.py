"""
287. 寻找重复数
给定一个包含 n + 1 个整数的数组 nums，其数字都在 [1, n] 范围内（包括 1 和 n），
可知至少存在一个重复的整数。假设 nums 只有一个重复的整数，返回这个重复的数。

你设计的解决方案必须不修改数组 nums 且只用常量级 O(1) 的额外空间。

示例 1：
输入：nums = [1,3,4,2,2]
输出：2

示例 2：
输入：nums = [3,1,3,4,2]  0 - 3 - 4 - 2 - 3 - 4 - 2 - 3
输出：3

示例 3：
输入：nums = [3,3,3,3,3]
输出：3

提示：
- 1 <= n <= 10^5
- nums.length == n + 1
- 1 <= nums[i] <= n
- nums 中只有一个整数出现两次或多次，其余整数均只出现一次

进阶：
- 如何证明 nums 中至少存在一个重复的数字？
- 可以在不修改数组 nums 的情况下解决这个问题吗？
- 可以只用常量级 O(1) 的额外空间解决这个问题吗？
"""

from typing import List


class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        # TODO: 实现（二分按值域计数）
        n = len(nums) - 1   # 数值 [1, n]
        left = 1
        right = n
        while left <= right:
            mid = (left + right) // 2  # 比如，1, 4 - mid:2; 1, 5- mid : 3
            cnt = sum(1 for x in nums if x <= mid)
            if cnt > mid:
                    right = mid - 1
            else:
                    left = mid + 1
        return left

    
    def findDuplicat2(self, nums: List[int]) -> int:
        # TODO: 实现（Floyd 快慢指针判圈：值映射成链表找环入口）
        fast = nums[0]
        slow = nums[0]
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break
        slow = nums[0]
        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]
        return slow

if __name__ == "__main__":
    sol = Solution()

    # 测试用例 1
    nums1 = [1, 3, 4, 2, 2]
    result1 = sol.findDuplicate(nums1)
    print(f"测试1: {result1}（期望: 2）")
    assert result1 == 2, f"期望 2，得到 {result1}"

    # 测试用例 2
    nums2 = [3, 1, 3, 4, 2]
    result2 = sol.findDuplicate(nums2)
    print(f"测试2: {result2}（期望: 3）")
    assert result2 == 3, f"期望 3，得到 {result2}"

    # 测试用例 3（全部相同）
    nums3 = [3, 3, 3, 3, 3]
    result3 = sol.findDuplicate(nums3)
    print(f"测试3: {result3}（期望: 3）")
    assert result3 == 3, f"期望 3，得到 {result3}"

    # 测试用例 4
    nums4 = [1, 4, 4, 2, 3]
    result4 = sol.findDuplicate(nums4)
    print(f"测试4: {result4}（期望: 4）")
    assert result4 == 4, f"期望 4，得到 {result4}"

    print("[OK] 所有测试通过！")
