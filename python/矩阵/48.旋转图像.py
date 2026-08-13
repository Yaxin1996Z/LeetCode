"""
48. 旋转图像
给定一个 n × n 的二维矩阵 matrix 表示一个图像。请你将图像顺时针旋转 90 度。
必须在原地修改。
"""

class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        n = len(matrix)
        for start in range(n // 2):
            end = n - 1 - start
            for i in range(start, end):
                matrix[start][i], matrix[i][end], matrix[end][-1-i], matrix[-1-i][start] =\
                matrix[-1-i][start], matrix[start][i], matrix[i][end], matrix[end][-1-i]
            

if __name__ == "__main__":
    solution = Solution()
    matrix = [[1,2,3],[4,5,6],[7,8,9]]
    solution.rotate(matrix)
    print(matrix)  # [[7,4,1],[8,5,2],[9,6,3]]

    matrix = [[5,1,9,11],[2,4,8,10],[13,3,6,7],[15,14,12,16]]
    solution.rotate(matrix)
    print(matrix)  # [[15,13,2,5],[14,3,4,1],[12,6,8,9],[16,7,10,11]]