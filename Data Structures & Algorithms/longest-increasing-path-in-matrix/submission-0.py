class Solution:
    def dfs(self, row, col, ROWS, COLS, prevVal, matrix, dp):
        if (
            row < 0 or row == ROWS or
            col < 0 or col == COLS or
            matrix[row][col] <= prevVal
        ):
            return 0

        if dp[row][col] != -1: return dp[row][col]

        res = 1
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        for dr, dc in directions:
            drow, dcol = row + dr, col + dc
            res = max(res, 1 + self.dfs(drow, dcol, ROWS, COLS, matrix[row][col], matrix, dp))
        
        dp[row][col] = res
        return dp[row][col]

    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        dp = [[-1 for _ in range(len(matrix[0]))] for _ in range(len(matrix))]
        ans = -1

        ROWS, COLS = len(matrix), len(matrix[0])

        for r in range(ROWS):
            for c in range(COLS):
                ans = max(ans, self.dfs(r, c, ROWS, COLS, -1, matrix, dp))
        
        return ans
        