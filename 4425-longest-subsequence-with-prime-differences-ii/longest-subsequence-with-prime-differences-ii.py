MAXX = 10**7
isPrime = [True] * MAXX
isPrime[0] = isPrime[1] = False

for i in range(2, MAXX):
    if isPrime[i]:
        for j in range(i * i, MAXX, i):
            isPrime[j] = False

class Solution:
    def longestGoodSubsequence(self, nums: list[int]) -> int:
        n = len(nums)
        dp = [1] * n

        for i in range(n):
            for j in range(i + 1, n):
                if isPrime[abs(nums[j] - nums[i])]:
                    dp[j] = max(dp[j], dp[i] + 1)
        
        return max(dp)
