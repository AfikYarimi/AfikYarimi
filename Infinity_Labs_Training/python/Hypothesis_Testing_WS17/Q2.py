import scipy.stats as stats

k, n, p = 0, 10, 1/6
never_roll_one = 1 - stats.binom.pmf(k, n, p)
print(never_roll_one)

k, n, p = 0, 1000, 1/6
never_roll_one = 1 - stats.binom.pmf(k, n, p)
print(never_roll_one)
