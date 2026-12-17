class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        mx_area = 0

        def dfs(r, c):
            if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] == 0:
                return 0
            
            count = 1
            grid[r][c] = 0
            count += dfs(r - 1, c)
            count += dfs(r + 1, c)
            count += dfs(r, c - 1)
            count += dfs(r, c + 1)

            return count
        
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    # print(r, c)
                    area = dfs(r, c)
                    # print(area)
                    mx_area = max(mx_area, area)
        
        return mx_area