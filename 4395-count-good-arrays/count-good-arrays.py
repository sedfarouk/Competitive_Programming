MOD = 10**9 + 7

class Solution:
    def countGoodArrays(self, nums: list[int]) -> int:
        n = len(nums)

        dp = [0] * 102

        for x in range(1, nums[0] + 1):
            dp[x] = 1

        for i in range(1, n):
            curr = [0] * 102

            for x in range(1, nums[i] + 1):
                curr[x] = (
                    dp[x - 1] + dp[x] + dp[x + 1]
                ) % MOD

            dp = curr

        return sum(dp) % MOD