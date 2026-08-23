"""
136. 只出现一次的数字
给你一个非空整数数组 nums，除了某个元素只出现一次以外，其余每个元素均出现两次。
找出那个只出现了一次的元素。

说明：你的算法应该具有线性时间复杂度。你可以不使用额外空间来实现吗？

示例 1：
输入：nums = [2,2,1]
输出：1

示例 2：
输入：nums = [4,1,2,1,2]
输出：4

提示：
- 1 <= nums.length <= 3 * 10^4
- -3 * 10^4 <= nums[i] <= 3 * 10^4
- 除某个元素仅出现一次外，其余每个元素恰好出现两次
"""

from typing import List


class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        # TODO: 实现（异或解法：a ^ a = 0，0 ^ a = a，全部异或即可，O(1) 空间；或哈希计数）
        res = 0 # 任何数和0异或都等于本身，自己和自己异或都等于0
        for num in nums:
            res ^= num
        return res


if __name__ == "__main__":
    sol = Solution()

    # 测试用例 1
    nums1 = [2, 2, 1]
    result1 = sol.singleNumber(nums1)
    print(f"测试1: {result1}（期望: 1）")
    assert result1 == 1, f"期望 1，得到 {result1}"

    # 测试用例 2
    nums2 = [4, 1, 2, 1, 2]
    result2 = sol.singleNumber(nums2)
    print(f"测试2: {result2}（期望: 4）")
    assert result2 == 4, f"期望 4，得到 {result2}"

    # 测试用例 3（单元素）
    nums3 = [1]
    result3 = sol.singleNumber(nums3)
    print(f"测试3: {result3}（期望: 1）")
    assert result3 == 1, f"期望 1，得到 {result3}"

    print("[OK] 所有测试通过！")
