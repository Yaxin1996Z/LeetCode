"""
303. 区域和检索 - 数组不可变
给定一个整数数组 nums，处理以下类型的多个查询：
计算索引 left 到 right（包含 left 和 right）之间的 nums 元素的和。
实现 NumArray 类。
"""

class NumArray:

    def __init__(self, nums: List[int]):
        self.s = [0] * (len(nums) + 1)
        for i, v in enumerate(nums):
            self.s[i + 1] = self.s[i] + v

    def sumRange(self, left: int, right: int) -> int:
        return self.s[right + 1] - self.s[left]


# Your NumArray object will be instantiated and called as such:
nums = [-2, 0, 3, -5, 2, -1]
obj = NumArray(nums)
print(obj.sumRange(0, 2), obj.sumRange(2, 5), obj.sumRange(0, 5))