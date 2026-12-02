class dsu:
    def __init__(self, n):
        self.par = [*range(n)]
        self.idx = [[i] for i in range(n)]

    def find(self, r):
        if self.par[r] == r: return r
        self.par[r] = self.find(self.par[r])
        return self.par[r]

    def join(self, x, y):
        rx, ry = self.find(x), self.find(y)
        
        if rx == ry: return
        if len(self.idx[rx]) > len(self.idx[ry]): rx, ry = ry, rx

        self.par[rx] = ry
        self.idx[ry].extend(self.idx[rx])
        self.idx[rx].clear()


class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        uf = dsu(n)
        ans = [""] * n

        for x, y in pairs:
            uf.join(x, y)

        for i in uf.idx:
            i.sort(key = lambda x:s[x])
            ti = sorted(i)

            for j, c in zip(i, ti):
                ans[c] = s[j]
        
        return "".join(ans)