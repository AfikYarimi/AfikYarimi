def knapsack(capacity, values, weights, n):
    if n == 0 or capacity == 0:
        return 0
    if weights[n-1] <= capacity:
        select = values[n-1] + knapsack(capacity - weights[n-1], values, weights, n-1)
    else:
        select = 0
    not_select = knapsack(capacity,values, weights, n-1)
    return max(select, not_select)

# values = [1, 7, 11]
# weights = [1, 2, 3]
# capacity = 5
weights = [12, 7, 11, 8, 9, 6, 4, 5, 3, 2]
values = [24, 13, 23, 15, 16, 10, 8, 9, 6, 4]
max_weight = 30
print(knapsack(capacity, values, weights, len(values)))