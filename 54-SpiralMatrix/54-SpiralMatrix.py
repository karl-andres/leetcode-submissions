# Last updated: 5/10/2026, 5:00:52 PM
class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        res = []

        while matrix:
            # go thorugh top row
            res.extend(matrix[0])
            matrix.pop(0)

            if matrix and matrix[0]:
                for i in range(len(matrix)):
                    res.append(matrix[i][-1])
                    matrix[i].pop()
            
            if matrix:
                res.extend(reversed(matrix[-1]))
                matrix.pop(-1)
            
            if matrix and matrix[0]:
                for i in range(len(matrix) - 1, -1, -1):
                    res.append(matrix[i][0])
                    matrix[i].pop(0)
            
        return res
