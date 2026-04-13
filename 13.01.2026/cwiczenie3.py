def zakupy(x):
    wagi = [12, 5, 2]

    INF = float("inf")
    dp = [INF] * (x + 1)
    dp[0] = 0

    for i in range(1, x + 1):
        for w in wagi:
            if i - w >= 0 and dp[i - w] != INF:
                dp[i] = min(dp[i], dp[i - w] + 1)

    return dp[x] if dp[x] != INF else -1


print(zakupy(127)) 
print(zakupy(100)) 