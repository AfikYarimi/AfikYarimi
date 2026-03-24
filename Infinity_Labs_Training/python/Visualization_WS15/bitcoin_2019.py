import pandas as pd
import matplotlib.pyplot as plt
from scipy.ndimage import gaussian_filter1d


def get_date_price(df):
    date_col = pd.to_datetime(df['Date'])
    price_col =df["Price"].copy()
    return date_col, price_col

def plot_data(date, price):
    fig, ax = plt.subplots()
    date = date.iloc[0:364]
    price = price[0:364]
    ax.plot(date, price)
    ax.set_ylim(0, price.max()* 1.1)
    month_start = pd.date_range(date.min(), date.max(), freq='MS')
    month_labels = month_start.strftime('%b')
    ax.set_xticks(month_start)
    ax.set_xticklabels(month_labels)
    ax.set_yticks([i for i in range(0, 13000, 2000)])
    ax.set_yticklabels([f'{i}' for i in range(0, 13, 2)])
    ax.set_xlabel("Time [Month]", fontsize=14)
    ax.set_ylabel("Price [k$]", fontsize=14)
    ax.set_title("Bitcoin Prices, Year - 2019", fontsize=18, fontweight="bold")
    ax.grid()
    plt.show()


if __name__ == '__main__':
    file_name = "bitcoin2019.csv"
    df = pd.read_csv(file_name)
    date, price = get_date_price(df)
    price_smoothed = gaussian_filter1d(price, sigma=5)
    plot_data(date, price_smoothed)
