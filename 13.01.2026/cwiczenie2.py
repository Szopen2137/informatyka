def monety(kwota, nominaly, sztuki):
    
    INF = float("inf")
    dp = [INF] * (kwota + 1)
    dp[0] = 0

    for nominal, ile in zip(nominaly, sztuki):
        nowy = dp[:]  

        for suma in range(kwota + 1):
            if dp[suma] == INF:
                continue

            
            for k in range(1, ile + 1):
                ns = suma + k * nominal
                if ns > kwota:
                    break
                nowy[ns] = min(nowy[ns], dp[suma] + k)

        dp = nowy

    return dp[kwota] if dp[kwota] != INF else -1


print(monety(11, [20, 10, 5, 2, 1], [100, 100, 100, 100, 100]))  # 2
print(monety(99, [20, 10, 5, 1], [1, 10, 1, 10]))                # 13