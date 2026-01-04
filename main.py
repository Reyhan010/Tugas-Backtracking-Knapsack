items = [
    ("P1",3,12), ("P2",4,18), ("P3",5,24), ("P4",6,30),
    ("P5",2,17), ("P6",1,8), ("P7",7,32), ("P8",3,14),
    ("P9",4,22), ("P10",5,28)
]

W = 16
n = len(items)

dp = [[0]*(W+1) for _ in range(n+1)]

for i in range(1, n+1):
    wt = items[i-1][1]
    val = items[i-1][2]
    for w in range(W+1):
        if wt <= w:
            dp[i][w] = max(dp[i-1][w], dp[i-1][w-wt] + val)
        else:
            dp[i][w] = dp[i-1][w]

# Rekonstruksi solusi
w = W
chosen = []
total_weight = 0

for i in range(n, 0, -1):
    if dp[i][w] != dp[i-1][w]:
        chosen.append(items[i-1][0])
        w -= items[i-1][1]
        total_weight += items[i-1][1]

print("=== HASIL KNAPSACK ===")
print("Nilai maksimum:", dp[n][W])
print("Item terpilih:", chosen)
print("Total berat:", total_weight)
