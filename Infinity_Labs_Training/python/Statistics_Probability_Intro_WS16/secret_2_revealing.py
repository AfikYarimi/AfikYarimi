import numpy as np
import matplotlib.pyplot as plt
import scipy.stats as stats
import seaborn as sns


data = np.load('secret2.npy')
print(np.min(data))
fig, ax = plt.subplots()
sns.kdeplot(data, ax=ax)
bounds = [(0, 5), (0, 100)]
dist = stats.expon
res = stats.fit(dist, data, bounds)
print(res)
plt.show()
# res = stats.expon.fit(data)
