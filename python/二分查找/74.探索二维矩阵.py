
"""
74. 搜索二维矩阵
给你一个满足两条属性的 m x n 整数矩阵：
- 每行的第一个数大于前一行的最后一个数
给你一个目标值 target，如果 target 在矩阵中返回 true，否则返回 false。
要求时间复杂度 O(log(m*n))。
"""

class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])
        left = 0
        right = m * n - 1
        while left <= right:
            mid = (left + right) // 2
            row = mid // n
            col = mid % n
            if matrix[row][col] == target:
                return True
            if matrix[row][col] < target:
                left = mid + 1
            else:
                right = mid -1
        return False
if __name__ == "__main__":
    solution = Solution()
    matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]]
    print(solution.searchMatrix(matrix, 3)) # true
    print(solution.searchMatrix(matrix, 13)) # false
    print(solution.searchMatrix(matrix, 60)) # true
    print(solution.searchMatrix(matrix, 61)) # false
    print(solution.searchMatrix(matrix, 10)) # true
    print(solution.searchMatrix(matrix, 8)) # false
