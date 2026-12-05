def pal(s):
    return s == s[::-1]
def cut(s):
    n = len(s)
    dp = [float('inf')] * n
    for i in range(n):
        for j in range(i + 1):
            if pal(s[j:i+1]):
                if j == 0:
                    dp[i] = 0
                else:
                    dp[i] = min (dp[i], dp[j-1] + 1)
    return dp[n-1]

string = 'aabcb'
part = cut(string)
print("Minimum partitions neeed: ", part)