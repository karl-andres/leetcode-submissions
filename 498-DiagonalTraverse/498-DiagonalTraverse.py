# Last updated: 5/10/2026, 4:56:06 PM
# r,d,d,r

class Solution:
    def findDiagonalOrder(self, mat: List[List[int]]) -> List[int]:
        rows = len(mat)
        cols = len(mat[0])
        res = []
        x = 0
        y = 0

        # diagonal directions (northeast, southwest), dir = 1 == northeast, dir = 0 == southwest
        direction = 1

        for _ in range(rows * cols):
            res.append(mat[y][x])

            if direction == 1: # travelling northeast
                if (x == cols - 1): # hit right wall
                    y += 1
                    direction = 0
                elif (y == 0): # hit top wall
                    x += 1
                    direction = 0
                else: # move northeast
                    x += 1
                    y -= 1
            else:
                if (y == rows - 1): # hit bottom wall
                    x += 1
                    direction = 1
                elif (x == 0): # hit left wall
                    y += 1
                    direction = 1
                else: # move southwest
                    x -= 1
                    y += 1
        
        return res