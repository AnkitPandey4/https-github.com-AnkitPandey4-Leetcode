import math


class Solution:

    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def lcm(x: int, y: int) -> int:
            return x * y // math.gcd(x, y)

        ab = lcm(a, b)
        bc = lcm(b, c)
        ac = lcm(a, c)
        abc = lcm(a, bc)

        def count_ugly(m: int) -> int:
            return (
                m // a
                + m // b
                + m // c
                - m // ab
                - m // bc
                - m // ac
                + m // abc
            )

        low, high = 1, 2 * 10**9
        while low < high:
            mid = low + (high - low) // 2
            if count_ugly(mid) >= n:
                high = mid
            else:
                low = mid + 1

        return low
