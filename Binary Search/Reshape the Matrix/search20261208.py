class Solution:
    def matrixReshape(self, mat: List[List[int]], r: int, c: int) -> List[List[int]]:
        m, n = len(mat), len(mat[0])
        if m*n!=r*c:
            return mat
        res = [[0]*c for _ in range(r)]
        for i in range(m):
            for j in range(n):
                k = i*n+j
                new_row = k//c
                new_col = k%c
                res[new_row][new_col] = mat[i][j]
        return res