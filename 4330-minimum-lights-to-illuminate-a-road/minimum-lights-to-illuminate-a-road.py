class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        t = [bool(x) for x in lights]

        c = 0
        for i in range(n):
            if c > 0: t[i] = True; c -= 1
            c = max(c, lights[i])

        c = 0
        for i in range(n - 1, -1, -1):
            if c > 0: t[i] = True; c -= 1
            c = max(c, lights[i])

        ans = i = 0
        while i < n:
            if not t[i]: i += 3; ans += 1
            else: i += 1         
        
        return ans