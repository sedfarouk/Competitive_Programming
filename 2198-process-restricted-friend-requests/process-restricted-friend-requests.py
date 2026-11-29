class DSU:
    def __init__(self, n):
        self.par = {i:i for i in range(n)}
        self.grps = {i:{i,} for i in range(n)}

    def find(self, r):
        if self.par[r] == r: return r
        self.par[r] = self.find(self.par[r])
        return self.par[r]

    def join(self, u, v):
        rx, ry = self.find(u), self.find(v)

        if rx == ry: return
        
        if len(self.grps[rx]) > len(self.grps[ry]):
            rx, ry = ry, rx

        self.par[rx] = ry
        self.grps[ry] |= self.grps[rx]

class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        dsu = DSU(n)
        m = len(requests)
        ans = [True] * m
        k = len(restrictions)

        for i in range(m):
            x, y = requests[i]
            px, py = dsu.find(x), dsu.find(y)
            add = True

            for j in range(k):
                nx, ny = restrictions[j]

                if (nx in dsu.grps[px] and ny in dsu.grps[py]) or (ny in dsu.grps[px] and nx in dsu.grps[py]):
                    add = False
            
            if add: dsu.join(px, py)
            else: ans[i] = False

        return ans
