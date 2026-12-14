from copy import deepcopy


class Solution:

    def countPyramids(self, grid: list[list[int]]) -> int:
        def count(dp: list[list[int]]) -> int:
            rows, cols = len(dp), len(dp[0])
            total = 0

            for r in range(rows - 2, -1, -1):
                for c in range(1, cols - 1):
                    if dp[r][c] == 1:
                        dp[r][c] = (
                            min(dp[r + 1][c - 1], dp[r + 1][c], dp[r + 1][c + 1])
                            + 1
                        )
                        total += dp[r][c] - 1

            return total

        regular = count(deepcopy(grid))
        inverse = count([row[:] for row in reversed(grid)])
        return regular + inverse
