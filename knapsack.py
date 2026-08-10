def knapsack_01(weights, values, capacity):
    n = len(weights)
    # dp[i][w] stores maximum value using a subset of first i items with capacity w
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(1, capacity + 1):
            if weights[i - 1] <= w:
                # Max of: 
                # 1. Including current item (value + subproblem remaining capacity)
                # 2. Excluding current item
                dp[i][w] = max(
                    values[i - 1] + dp[i - 1][w - weights[i - 1]],
                    dp[i - 1][w]
                )
            else:
                # Item cannot fit, skip it
                dp[i][w] = dp[i - 1][w]

    return dp[n][capacity]

# Example Usage
weights = [2, 3, 4, 5]
values = [3, 4, 5, 6]
capacity = 5

max_val = knapsack_01(weights, values, capacity)
print("Maximum 0/1 Knapsack Value:", max_val)  # Output: 7 (items with weight 2 and 3)