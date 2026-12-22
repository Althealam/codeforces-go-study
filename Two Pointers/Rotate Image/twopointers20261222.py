class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        n = len(matrix)
        # 转置矩阵
        for i in range(n): # 遍历每一行
            for j in range(i+1, n): # 遍历每一列
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
        
        # 反转每一行
        for i in range(n):
            left, right = 0, n-1
            while left<=right:
                matrix[i][left], matrix[i][right] = matrix[i][right], matrix[i][left]
                left+=1
                right-=1
        return matrix