from collections import defaultdict
from heapq import heapify, heappop

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        par = list(range(n))
        sz = [1] * n

        def find(x):
            if par[x] != x:
                par[x] = find(par[x])
            return par[x]

        def union(x, y):
            x, y = find(x), find(y)
            if x == y:
                return

            if sz[x] < sz[y]:
                x, y = y, x

            par[y] = x
            sz[x] += sz[y]

        for x, y in pairs:
            union(x, y)

        groups = defaultdict(list)

        for i, c in enumerate(s):
            groups[find(i)].append(c)

        for chars in groups.values():
            heapify(chars)

        ans = []

        for i in range(n):
            ans.append(heappop(groups[find(i)]))

        return ''.join(ans)