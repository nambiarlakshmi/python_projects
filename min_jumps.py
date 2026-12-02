def jumps(nums):
    n = len(nums)
    dp = [float('inf')] * n
    dp[0] = 0
    for i in range(1, n):
        for j in range(i):
            if j + nums[j] >= i:
                dp[i] = min(dp[i], dp[j] + 1)
    return dp[n-1]

nums = [2, 3, 1, 1, 4]
min = jumps(nums)
print("Minimum number of jumps needed: ", min)