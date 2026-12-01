class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        l, r = 0, 2 * 10**9 + 1
        while l <= r:
            m = l + (r - l) // 2
            res = (m // a + m // b + m // c) - (m // lcm(a, b)) - (m // lcm(b, c)) - (m // lcm(a, c)) + (m // lcm(a, b, c))

            if res == n:
                return max((m // a) * a, (m // b) * b, (m // c) * c)
            elif res < n:
                l = m + 1
            else:
                r = m - 1