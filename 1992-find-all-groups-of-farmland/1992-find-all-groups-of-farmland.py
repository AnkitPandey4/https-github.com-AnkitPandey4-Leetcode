class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        rows, cols = len(land), len(land[0])
        res = []

        for r in range(rows):
            for c in range(cols):
                if land[r][c] == 1:
                    top_is_one = r > 0 and land[r - 1][c] == 1
                    left_is_one = c > 0 and land[r][c - 1] == 1
                    if top_is_one or left_is_one:
                        continue

                    r2 = r
                    while r2 + 1 < rows and land[r2 + 1][c] == 1:
                        r2 += 1

                    c2 = c
                    while c2 + 1 < cols and land[r][c2 + 1] == 1:
                        c2 += 1

                    res.append([r, c, r2, c2])

        return res
