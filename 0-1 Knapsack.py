import random

try:
    n = int(input("Enter the number of items: "))
    W = int(input("Enter the knapsack capacity: "))
except ValueError:
    print("Invalid input.")
    exit()

weights = [random.randint(1, 20) for _ in range(n)]
profits = [random.randint(10, 100) for _ in range(n)]

print(f"\nGenerated Weights: {weights}")
print(f"Generated Profits: {profits}\n")

dp = [[0 for _ in range(W + 1)] for _ in range(n + 1)]

for i in range(1, n + 1):
    for w in range(1, W + 1):
        if weights[i-1] <= w:
            dp[i][w] = max(profits[i-1] + dp[i-1][w - weights[i-1]], dp[i-1][w])
        else:
            dp[i][w] = dp[i-1][w]

max_profit = dp[n][W]

selected_items = []
w = W
for i in range(n, 0, -1):
    if dp[i][w] != dp[i-1][w]:
        selected_items.append((i, weights[i-1], profits[i-1]))
        w -= weights[i-1]

selected_items.reverse()

print(f"Maximum Profit Achieved: {max_profit}")
print(f"Number of items selected: {len(selected_items)}")
print("Selected Items Details:")
for item in selected_items:
    print(f"  -> Item {item[0]}: Weight = {item[1]}, Profit = {item[2]}")
