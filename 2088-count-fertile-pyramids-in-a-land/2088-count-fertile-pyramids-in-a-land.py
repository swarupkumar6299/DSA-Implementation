class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        # Counts regular pyramids (apex on top, widening downward)
        def count(g):
            m, n = len(g), len(g[0])

            # dp[i][j] = height of the largest pyramid with apex at (i, j)
            # (0 if the cell is barren)
            dp = [[0] * n for _ in range(m)]
            total = 0

            # Go bottom-up, since a cell depends on the row below it
            for i in range(m - 1, -1, -1):
                for j in range(n):
                    # Barren cell: no pyramid can have its apex here
                    if g[i][j] == 0:
                        continue

                    # Last row or left/right edge: nothing fits below the apex,
                    # so the best we can do is a single cell (height 1)
                    if i == m - 1 or j == 0 or j == n - 1:
                        dp[i][j] = 1
                    else:
                        # The pyramid is limited by the smallest of the three
                        # cells below it (down-left, down, down-right)
                        dp[i][j] = 1 + min(dp[i+1][j-1], dp[i+1][j], dp[i+1][j+1])

                    # A height-h pyramid also contains pyramids of heights 2..h
                    # (height 1 is a single cell, which doesn't count),
                    # so this cell contributes h - 1 pyramids
                    total += dp[i][j] - 1

            return total

        # Regular pyramids + inverse pyramids.
        # Flipping the grid upside down turns inverse pyramids into regular ones.
        return count(grid) + count(grid[::-1])