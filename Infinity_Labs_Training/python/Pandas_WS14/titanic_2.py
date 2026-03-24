import pandas as pd
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

def exercise_2_a_c(df):
    sex_survive = df.groupby(["Sex", "Survived"])
    print(sex_survive.size())
    pclass_survive = df.groupby(["Pclass", "Survived"])
    print(pclass_survive.size())
    sex_pclass_survive = df.groupby(["Pclass", "Sex", "Survived"])
    print(sex_pclass_survive.size())
    sex_pclass_surv_vals = sex_pclass_survive.size().unstack()
    sex_pclass_surv_vals.plot(kind="bar", figsize=(10, 6))
    plt.title("Survived & Did not Survived as Function of Sex & Pclass")
    plt.xlabel("Sex [M/F] - Pclass [0/1/2]")
    plt.ylabel("Passengers No. [#]")
    plt.legend(["Did not Survive", "Survived"], title="Survival Status")
    plt.show()

def exercise_2_b(df):
    age_group = df.groupby("Age")
    print(age_group.size())

def exercise_2_d(df):
    df_surv_ticket = pd.concat([df["Fare"], df["Survived"]], axis=1)
    df_surv_ticket.sort_values(by='Fare', inplace=True)
    data = df_surv_ticket.groupby(["Fare", "Survived"]).size().unstack(fill_value=0)
    no_surv_cum_sum = data[0].cumsum()
    surv_cum_sum = data[1].cumsum()
    indexes = data.index
    comulative_surv_rate = []
    for i in indexes:
        # comulative_surv_rate.append(surv_cum_sum[i] * 100 / (surv_cum_sum[i] + no_surv_cum_sum[i]))
        comulative_surv_rate.append(surv_cum_sum[i] * 100 / df.shape[0])

    plt.scatter(indexes, comulative_surv_rate)
    plt.xlabel("Passenger Fare [$]")
    plt.ylabel("Commulative Survived Rate [%]")
    plt.title("Commulative Survived Rate as function of Passenger Fare")
    plt.ylim(0, 100)
    plt.show()

def exercise_2_e(df):
    df_surv_age = pd.concat([df["Age"], df["Survived"]], axis=1)
    df_surv_age.sort_values(by='Age', inplace=True)
    df_surv_age.dropna(inplace=True)
    data = df_surv_age.groupby(["Age", "Survived"]).size().unstack(fill_value=0)
    no_surv_cum_sum = data[0].cumsum()
    surv_cum_sum = data[1].cumsum()
    indexes = data.index
    comulative_surv_rate = []
    for i in indexes:
        # comulative_surv_rate.append(surv_cum_sum[i] * 100 / (surv_cum_sum[i] + no_surv_cum_sum[i]))
        comulative_surv_rate.append(surv_cum_sum[i] * 100 / df.shape[0])


    plt.scatter(indexes, comulative_surv_rate)
    plt.xlabel("Passenger Age [years]")
    plt.ylabel("Commulative Survived Rate [%]")
    plt.title("Commulative Survived Rate as function of Age")
    plt.ylim(0, 100)
    plt.show()

def exercise_2_f(df):
    df_surv_age = pd.concat([df["Fare"], df["Age"], df["Survived"]], axis=1)
    df_surv_age.sort_values(by='Age', inplace=True)
    data = df_surv_age.groupby(["Fare", "Age", "Survived"]).size().unstack(fill_value=0)
    no_surv_cum_sum = data[0].cumsum()
    surv_cum_sum = data[1].cumsum()
    indexes = data.index
    comulative_surv_rate = []
    for i in indexes:
        # comulative_surv_rate.append(surv_cum_sum[i] * 100 / (surv_cum_sum[i] + no_surv_cum_sum[i]))
        comulative_surv_rate.append(surv_cum_sum[i] * 100 / df.shape[0])

    x = indexes.get_level_values(0)
    y = indexes.get_level_values(1)
    z = comulative_surv_rate
    # plt.scatter(x, y, comulative_surv_rate)
    fig = plt.figure()
    ax = fig.add_subplot(111, projection='3d')
    ax.scatter(x, y, z, c='b', marker='o')

    ax.set_xlabel('Fare [$]')
    ax.set_ylabel('Age [Years]')
    ax.set_zlabel('Commulative Survived Rate [%]')
    ax.set_title('Commulative Survived Rate as function of Passenger Fare & Age')
    plt.show()

def main():
    file_name = "Titanic-Dataset.csv"
    pd.set_option('display.max_columns', None)
    df = pd.read_csv(file_name)
    # exercise_2_a_c(df)
    # exercise_2_b(df)
    # exercise_2_d(df)
    # exercise_2_e(df)
    exercise_2_f(df)

if __name__ == '__main__':
    main()