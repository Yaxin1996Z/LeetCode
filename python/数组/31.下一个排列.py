"""
31. 下一个排列
整数数组的下一个排列是指其整数的下一个字典序更大的排列。
更正式地，如果数组的所有排列根据其字典顺序从小到大排列在一个容器中，
那么数组的下一个排列就是在这个有序容器中排在它后面的那个排列。
如果不存在下一个更大的排列，那么这个数组必须重排为字典序最小的排列（即，其元素按升序排列）。

例如，arr = [1,2,3] 的下一个排列是 [1,3,2]。
类似地，arr = [2,3,1] 的下一个排列是 [1,2,3]。
而 arr = [3,2,1] 的下一个排列是 [1,2,3]，因为 [3,2,1] 不存在一个字典序更大的排列。

给你一个整数数组 nums，找出 nums 的下一个排列。
必须原地修改，只允许使用额外常数空间。

示例 1：
输入：nums = [1,2,3]
输出：[1,3,2]

示例 2：
输入：nums = [3,2,1]
输出：[1,2,3]

示例 3：
输入：nums = [1,1,5]
输出：[1,5,1]

提示：
- 1 <= nums.length <= 100
- 0 <= nums[i] <= 100
"""

from typing import List


class Solution:
    def nextPermutation(self, nums: List[int]) -> None:
        # TODO: 实现（从右向左找第一个升序对，交换后反转右侧区间，原地 O(1) 空间）
        def reverse(i: int, j: int):
            while i < j:
                nums[i], nums[j] = nums[j], nums[i]
                i += 1
                j -= 1
        n = len(nums)
        if n <= 1:
            return
        
        for i in range(n - 2, -1, -1):
            # 从右往左，寻找第一个升序对
            if nums[i] >= nums[i + 1]:
                continue
            # 寻找最小的大于nums[i]的数进行交换
            j = n - 1
            while nums[j] <= nums[i]:
                j -= 1
            nums[j], nums[i] = nums[i], nums[j]
            reverse(i + 1, n - 1)
            break
        else:
            # 如果全部降序，直接反转整个序列
            reverse(0, n - 1)
            


if __name__ == "__main__":
    sol = Solution()

    # 测试用例 1
    nums1 = [1, 2, 3]
    sol.nextPermutation(nums1)
    print(f"测试1: {nums1}（期望: [1, 3, 2]）")
    assert nums1 == [1, 3, 2], f"期望 [1, 3, 2]，得到 {nums1}"

    # 测试用例 2（字典序最大，重排为最小）
    nums2 = [3, 2, 1]
    sol.nextPermutation(nums2)
    print(f"测试2: {nums2}（期望: [1, 2, 3]）")
    assert nums2 == [1, 2, 3], f"期望 [1, 2, 3]，得到 {nums2}"

    # 测试用例 3（含重复元素）
    nums3 = [1, 1, 5]
    sol.nextPermutation(nums3)
    print(f"测试3: {nums3}（期望: [1, 5, 1]）")
    assert nums3 == [1, 5, 1], f"期望 [1, 5, 1]，得到 {nums3}"

    # 测试用例 4
    nums4 = [1, 3, 2]
    sol.nextPermutation(nums4)
    print(f"测试4: {nums4}（期望: [2, 1, 3]）")
    assert nums4 == [2, 1, 3], f"期望 [2, 1, 3]，得到 {nums4}"

    print("[OK] 所有测试通过！")
