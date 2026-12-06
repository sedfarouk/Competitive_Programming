class Solution:
    def countServers(self, n: int, logs: List[List[int]], x: int, queries: List[int]) -> List[int]:
        m = len(logs)
        logs.sort(key=lambda x:x[1])
        idx = {queries[i]: i for i in range(len(queries))}
        queries.sort()
        ans = [0] * len(queries)
        i = j = p = 0
        s = {}

        for q in queries: 
            while j < i and logs[j][1] < q - x:
                if logs[j][1] >= p and logs[j][0] in s:
                    s[logs[j][0]] -= 1

                    if s[logs[j][0]] == 0: del s[logs[j][0]]
                j += 1

            while i < m and logs[i][1] <= q:
                if (q - x) <= logs[i][1]:
                    s[logs[i][0]] = s.get(logs[i][0], 0) + 1
                i += 1

            ans[idx[q]] = n - len(s) 
            p = q - x

        return ans