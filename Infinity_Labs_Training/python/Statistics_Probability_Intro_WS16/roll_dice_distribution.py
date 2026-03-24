from scipy.stats import beta
import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 1, 101, endpoint=True)
a, b = 5, 5
pdf = beta.pdf(x, a, b)
fig,ax = plt.subplots(nrows=1, ncols=1)
ax.plot(x, beta.pdf(x, a, b), label=f"\u03B1: {a}, \u03B2: {b}, \u03bc: {(a)/(a+b):.3f}")
ax.plot(x, beta.pdf(x, a+1, b), label=f"\u03B1: {a+1}, \u03B2: {b}, \u03bc: {(a+1)/(a+1+b):.3f}", color='red')
ax.plot(x, beta.pdf(x, a+2, b), label=f"\u03B1: {a+2}, \u03B2: {b}, \u03bc: {(a+2)/(a+2+b):.3f}", color='orange')
ax.plot(x, beta.pdf(x, a+3, b), label=f"\u03B1: {a+3}, \u03B2: {b}, \u03bc: {(a+3)/(a+3+b):.3f}", color='orange')
ax.plot(x, beta.pdf(x, a+4, b), label=f"\u03B1: {a+4}, \u03B2: {b}, \u03bc: {(a+4)/(a+4+b):.3f}", color='purple')
ax.plot(x, beta.pdf(x, a+5, b), label=f"\u03B1: {a+5}, \u03B2: {b}, \u03bc: {(a+5)/(a+5+b):.3f}", color='black')
plt.legend()
plt.xlabel("Coin Probability [%]")
plt.ylabel("PDF of Coin Probability [%]")
plt.title("Beta Distribution - For 5 Toses on Unknown Loaded Coin", fontweight='bold')
plt.show()