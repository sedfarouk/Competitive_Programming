class Solution:
    def countServers(self, n: int, logs: List[List[int]], x: int, queries: List[int]) -> List[int]:
        m, l = len(logs), len(queries)
        logs.sort(key=lambda x:x[1])
        idx = {queries[i]: i for i in range(l)}
        queries.sort()
        ans = [0] * l
        i = j = 0
        s = {}

        for k, q in enumerate(queries): 
            while i < m and logs[i][1] <= q:
                if (q - x) <= logs[i][1]:
                    s[logs[i][0]] = s.get(logs[i][0], 0) + 1
                i += 1
            ans[idx[q]] = n - len(s) 

            while j < i and k+1 < l and logs[j][1] < queries[k+1] - x:
                if logs[j][0] in s and logs[j][1] >= q - x:
                    s[logs[j][0]] -= 1

                    if s[logs[j][0]] == 0: del s[logs[j][0]]
                j += 1
                
        return ans