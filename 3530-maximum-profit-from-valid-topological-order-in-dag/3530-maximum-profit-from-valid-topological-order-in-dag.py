class Solution:
    def maxProfit(self, n: int, edges: list[list[int]], score: list[int]) -> int:
        prereq = [0] * n
        for u, v in edges:
            prereq[v] |= 1 << u

        full_mask = (1 << n) - 1
        NEG_INF = -10**18
        dp = [NEG_INF] * (1 << n)
        dp[0] = 0

        for mask in range(full_mask):
            cur = dp[mask]
            if cur == NEG_INF:
                continue
            pos = mask.bit_count() + 1
            for v in range(n):
                bit = 1 << v
                if not (mask & bit) and (mask & prereq[v]) == prereq[v]:
                    nxt = mask | bit
                    cand = cur + score[v] * pos
                    if cand > dp[nxt]:
                        dp[nxt] = cand

        return dp[full_mask]
