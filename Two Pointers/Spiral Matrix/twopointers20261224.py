class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        left, right = 0, len(matrix[0])-1
        top, bottom = 0, len(matrix)-1
        nums = []
        while left<=right and top<=bottom:
            # 向右
            for j in range(left, right+1):
                nums.append(matrix[top][j])
            top+=1

            # 向下
            for i in range(top, bottom+1):
                nums.append(matrix[i][right])
            right-=1

            # 向左
            if top<=bottom:
                for j in range(right, left-1, -1):
                    nums.append(matrix[bottom][j])
                bottom-=1
            
            # 向上
            if left<=right:
                for i in range(bottom, top-1, -1):
                    nums.append(matrix[i][left])
                left+=1
        
        return nums
