from scipy.stats import binom, expon, norm
import matplotlib.pyplot as plt
import numpy as np

n, p = 7, 0.3
x = np.arange(binom.ppf(0.01, n, p), binom.ppf(0.99, n, p))
y = binom.pmf(x, n, p)
binom_arr = np.column_stack((x, y))
fig, ax = plt.subplots(nrows=1, ncols=1)
ax.plot(x, y, 'bo', ms=8, label='Binom PMF')
ax.vlines(x, 0, y, colors='b', lw=5, alpha=0.5)
# plt.show()
np.save('Binom_Array_Secret_Params.npy', binom_arr)

lamda = 1.5
x = np.linspace(0.1, 5, 100)
y = expon.pdf(x, loc=0, scale=1/lamda)
exp_arr = np.column_stack((x, y))
fig, ax = plt.subplots(nrows=1, ncols=1)
ax.plot(x, y, label='Expon PDF')
# plt.show()
np.save('Expon_Array_Secret_Params.npy', binom_arr)

x = np.linspace(0, 6, 100)
mean, std = 3, 1
y = norm.pdf(x, loc=mean, scale=std)
norm_arr = np.column_stack((x, y))
fig, ax = plt.subplots(nrows=1, ncols=1)
ax.plot(x, y, label='Norm PDF')
# plt.show()
np.save('Complete_Secret.npy', binom_arr)