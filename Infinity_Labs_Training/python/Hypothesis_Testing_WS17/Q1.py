import scipy.stats as stats

k, n, p = 7, 10, 0.5
p_bigger_eight = 1 - stats.binom.cdf(k, n, p)
print(p_bigger_eight)

k, n, p = 79, 100, 0.5
p_bigger_eighty = 1 - stats.binom.cdf(k, n, p)
print(p_bigger_eighty)