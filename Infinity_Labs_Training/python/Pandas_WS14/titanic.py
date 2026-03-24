"""
Title: Titanic Dataset
Description: Analysis the Visualization of significant properties of the Titanic dataset
Author: Afik Yarimi
Reviewer: Liron Tadijev

Infinity Labs R&D AI4
"""

import pandas as pd
import matplotlib.pyplot as plt

def exercise_1_a(df):
    print(df.describe)
    print(df.head())

def exercise_1_b(df):
    print(df.info())

def exercise_1_c(df):
    plt.figure()
    age_ser = df['Age']
    age_ser.hist(bins=30)
    plt.xlabel("Age [years]")
    plt.ylabel("Frequency [#No.]")
    title = "Histogram of Age Distribution"
    note = "Since there are holes here and not continuous gaussian hist, Age NaN distributed randomly over data."
    plt.suptitle(title, fontsize=20, y=0.94)  #
    plt.title(note, fontsize=14)
    plt.show()

def main():
    file_name = "Titanic-Dataset.csv"
    pd.set_option('display.max_columns', None)
    df = pd.read_csv(file_name)
    exercise_1_c(df)
    a = 5

if __name__ == '__main__':
    main()

# def exercise_1_c(df):
    # filt_nan_age = df[df['Age'].isnull()]
    # print(f"Total: No. of no-survivals / No. passengers is: {df["Pclass"].value_counts()[2]} / {df.shape[0]} = {df["Pclass"].value_counts()[2] * 100 / df.shape[0]:.2f} %")
    # print(f"NaN Age Data: No. of no-survivals / No. passengers is: {filt_nan_age["Pclass"].value_counts()[2]} / {filt_nan_age.shape[0]} = {filt_nan_age["Pclass"].value_counts()[2] * 100 / filt_nan_age.shape[0]:.2f} %")
    # age_ser = df['Age']
    # for i in range(0, 100, 10):
    #     filt_age = age_ser[i < age_ser <= i+10]
    #     null_filt_age_count = filt_age.isnull().count()
    #     print("")
    # sorted_age_df = df.sort_values(by='Age')['Age']
    # print(sorted_age_df)
    # a = 5
    # age_grouped = df.groupby("Age")
    # print(age_grouped["Pclass"].mean())

# plt.figure()
# cabin_ser = df['Cabin']
# cabin_ser.hist(bins=30)
# plt.xlabel("Cabin [years]")
# plt.ylabel("Frequency [#No.]")
# title = "Histogram of Cabin Distribution"
# note = "Since there are holes here and not continuous gaussian hist, Cabin NaN distributed randomly over data."
# plt.suptitle(title, fontsize=20, y=0.94)  #
# plt.title(note, fontsize=14)
# plt.show()
# df["Age"].fillna(0, inplace=True)
# df["Cabin"].fillna("None", inplace=True)
