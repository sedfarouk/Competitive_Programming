class DSU:
    def __init__(self, n):
        self.par = list(range(n))
        self.sz = [1] * n

    def find(self, x):
        if self.par[x] != x:
            self.par[x] = self.find(self.par[x])
        return self.par[x]

    def union(self, x, y):
        x, y = self.find(x), self.find(y)

        if x == y:
            return

        if self.sz[x] < self.sz[y]:
            x, y = y, x

        self.par[y] = x
        self.sz[x] += self.sz[y]


class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        uf = DSU(n)

        for x, y in pairs:
            uf.union(x, y)

        groups = [[] for _ in range(n)]

        for i in range(n):
            groups[uf.find(i)].append(i)

        ans = list(s)

        for group in groups:
            if len(group) <= 1:
                continue

            chars = sorted(s[i] for i in group)

            for i, c in zip(group, chars):
                ans[i] = c

        return ''.join(ans)