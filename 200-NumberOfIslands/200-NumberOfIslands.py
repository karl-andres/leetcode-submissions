# Last updated: 5/10/2026, 4:56:17 PM
class Solution:
    def turnToZero(self, r, c, rows, cols, grid):
        if r < 0 or r >= rows or c < 0 or c >= cols:
            return
        if grid[r][c] == '0':
            return
        
        grid[r][c] = '0'
        self.turnToZero(r + 1, c, rows, cols, grid)
        self.turnToZero(r - 1, c, rows, cols, grid)
        self.turnToZero(r, c + 1, rows, cols, grid)
        self.turnToZero(r, c - 1, rows, cols, grid)
        return

    def numIslands(self, grid: List[List[str]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        total = 0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == '1':
                    total += 1
                    self.turnToZero(r, c, rows, cols, grid)
        
        return total