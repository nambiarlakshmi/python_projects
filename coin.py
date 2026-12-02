def min_coins(coins, target):
    dp = [float('inf')] * (target+1)
    dp[0] = 0
    for i in range(1, target+1):
        for coin in coins:
            if coin <= i:
                dp[i] = min(dp[i], dp[i-coin]+1)
    return dp[target]

amount = 11
coin = [1, 2, 5]
print(min_coins(coin, amount))
