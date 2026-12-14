class Solution:
    def countPyramids(self, g: list[list[int]]) -> int:
        m, n = len(g), len(g[0])
        g1 = [[0] * n for _ in range(m)]
        ans = 0

        for i in range(m):
            g1[i][-1] = g[i][-1]
            for j in range(n - 2, -1, -1): 
                g1[i][j] = (g1[i][j + 1] + 1) if g[i][j] == g[i][j + 1] == 1 else g[i][j]

        for i in range(m):
            g1[i][0] = min(g1[i][0], g[i][0])
            for j in range(1, n): 
                g1[i][j] = min(g1[i][j], (g1[i][j - 1] + 1) if g[i][j] == g[i][j - 1] == 1 else g[i][j])
                

        for i in range(n):
            c = 0
            for j in range(m):
                if g1[j][i] > c:
                    c += 1
                elif c > 0:
                    c = g1[j][i]
                ans += max(0, c - 1)

        for i in range(n):
            c = 0
            for j in range(m - 1, -1, -1):
                if g1[j][i] > c:
                    c += 1
                elif c > 0:
                    c = g1[j][i]
                ans += max(0, c - 1)

        return ans
                