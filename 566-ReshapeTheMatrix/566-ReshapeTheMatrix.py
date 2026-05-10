# Last updated: 5/10/2026, 4:56:02 PM
class Solution:
    def matrixReshape(self, mat: List[List[int]], r: int, c: int) -> List[List[int]]:
        orig_rows = len(mat)
        orig_cols = len(mat[0])
        num_elements = orig_rows * orig_cols
        num_new_elements = r * c

        if num_elements != num_new_elements:
            return mat
        
        y = 0
        x = 0
        res = [[0] * c for _ in range(r)]
        for i in range(orig_rows):
            for j in range(orig_cols):
                res[y][x] = mat[i][j]
                if x + 1 == c and y + 1 < r:
                    y += 1
                    x = 0
                else:
                    x += 1
        return res