class DSU:
    def __init__(self, n, restrictions):
        self.par = [*range(n)]
        self.members = [{i,} for i in range(n)]
        self.enemies = [set() for i in range(n)]

        for u, v in restrictions:
            self.enemies[u].add(v)
            self.enemies[v].add(u)

    def find(self, r):
        if self.par[r] == r: return r
        self.par[r] = self.find(self.par[r])
        return self.par[r]

    def join(self, u, v):
        rx, ry = self.find(u), self.find(v)

        if rx == ry: 
            return True

        if self.enemies[rx].intersection(self.members[ry]):
            return False

        if len(self.members[rx]) > len(self.members[ry]):
            rx, ry = ry, rx

        self.par[rx] = ry
        self.members[ry] |= self.members[rx]
        self.enemies[ry] |= self.enemies[rx]

        return True


class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        dsu = DSU(n, restrictions)
        m = len(requests)
        ans = []

        for u, v in requests:
            ans.append(dsu.join(u, v))        

        return ans
