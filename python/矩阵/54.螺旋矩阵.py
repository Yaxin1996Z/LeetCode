"""
54. 螺旋矩阵
给你一个 m 行 n 列的矩阵 matrix，请按照顺时针螺旋顺序，返回矩阵中的所有元素。
"""

class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        m = len(matrix)
        n = len(matrix[0])

        up = 0
        down = m - 1
        left = 0
        right = n - 1

        res = []
        while left <= right and up <= down:
            for i in range(left, right + 1):
                res.append(matrix[up][i])
            up += 1
            if up > down:
                break
            for i in range(up, down + 1):
                res.append(matrix[i][right])
            right -= 1
            if right < left:
                break
            for i in range(right, left - 1, -1):
                res.append(matrix[down][i])
            down -= 1
            for i in range(down, up - 1, -1):
                res.append(matrix[i][left])
            left += 1
        return res

if __name__ == "__main__":
    solution = Solution()
    matrix = [[1,2,3],[4,5,6],[7,8,9]]
    print(solution.spiralOrder(matrix))  # [1,2,3,6,9,8,7,4,5]


    matrix = [[1,2,3,4],[5,6,7,8],[9,10,11,12]]
    print(solution.spiralOrder(matrix))  # [1,2,3,4,8,12,11,10,9,5,6,7]

    matrix = [[1,2,3,4],[5,6,7,8],[9,10,11,12],[13,14,15,16]]
    print(solution.spiralOrder(matrix))  # [1,2,3,4,8,12,16,15,14,13,9,5,6,7,11,10]
