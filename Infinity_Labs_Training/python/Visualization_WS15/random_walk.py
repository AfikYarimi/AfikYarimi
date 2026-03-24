import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.ticker import FuncFormatter


def plot_1d_data(y, *args):
    fig, axs = plt.subplots(2, 2)
    axs[0][0].hist(y, bins =100, edgecolor='black')
    axs[0][0].set_title("Histogram", fontweight='bold', fontsize=14)
    axs[0][0].set_xlabel("Distance [m]", fontsize=14)
    axs[0][0].set_ylabel("Occurrences [#]", fontsize=14)
    sns.kdeplot(y, ax=axs[0][1], fill=True)
    axs[0][1].set_xlabel("Distance [m]", fontsize=14)
    axs[0][1].set_ylabel("PDF [1/m]", fontsize=14)
    axs[0][1].set_title("KDE Plot", fontweight='bold', fontsize=14)
    sns.boxplot(y, ax=axs[1][0])
    axs[1][0].set_title("Box Plot", fontweight='bold', fontsize=14)
    axs[1][0].set_ylabel("Occurrences [#]", fontsize=14)
    sns.violinplot(y, ax=axs[1][1])
    axs[1][1].set_title("Violin Plot", fontweight='bold', fontsize=14)
    axs[1][1].set_ylabel("Occurrences [#]", fontsize=14)
    fig.suptitle(f"Random Walk - No. of walks: {args[0]}, Steps per walk: {args[1]}, Step: 1 or -1 [m]", fontsize=18, fontweight='bold')
    plt.subplots_adjust(hspace=0.4)
    plt.show()

def plot_1d_random_walk():
    samples_num = 10000
    steps = 10000
    # max_step = 5
    # random_walks = np.random.randint(0, max_step+1, (samples_num, steps))
    # total_walk = np.sum(random_walks, axis=1)
    # plot_1d_data(total_walk, samples_num, steps, max_step)
    random_walks = 2 * np.random.randint(0, 2, (samples_num, steps)) - 1
    total_walk = np.sum(random_walks, axis=1)
    plot_1d_data(total_walk, samples_num, steps)

def plot_2d_data(x, y, *args):
    fig, axs = plt.subplots(1, 2)
    sns.histplot(x=x, y=y, bins=100, cmap="viridis", cbar=True, ax=axs[0], fill=True, cbar_kws={'label': "Occurrences [#]"})
    axs[0].set_xlabel("x [m]", fontsize=14)
    axs[0].set_ylabel("y [m]", fontsize=14)
    axs[0].set_title("2D Histogram", fontweight='bold', fontsize=14)
    kde = sns.kdeplot(x=x, y=y, ax=axs[1], cmap="viridis", fill=True, levels=20)
    cbar = fig.colorbar(kde.collections[0], ax=axs[1], label="PDF " + r"$[10^{3} / m^{2}]$")
    cbar.ax.yaxis.set_major_formatter(FuncFormatter(lambda x, pos: f"{x*1e3:.2f}"))
    axs[1].set_xlabel("x [m]", fontsize=14)
    axs[1].set_ylabel("y [m]", fontsize=14)
    axs[1].set_title("2D KDE Plot", fontweight='bold', fontsize=14)
    fig.suptitle(f"2D Random Walk - No. of walks: {args[0]}, Steps per walk: {args[1]}, Step: 1 or -1 [m], Same steps each axis", fontsize=18, fontweight='bold')
    plt.show()


def plot_2d_random_walk():
    samples_num = 10000
    steps = 1000
    random_walks_x = 2 * np.random.randint(0, 2, (samples_num, steps)) - 1
    total_walk_x = np.sum(random_walks_x, axis=1)
    random_walks_y = 2 * np.random.randint(0, 2, (samples_num, steps)) - 1
    total_walk_y = np.sum(random_walks_y, axis=1)
    plot_2d_data(total_walk_x, total_walk_y, samples_num, steps)

if __name__ == "__main__":
    plot_1d_random_walk()
    plot_2d_random_walk()
