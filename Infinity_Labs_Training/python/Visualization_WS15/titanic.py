import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def plot_age_distribution(age):
    fig, axs = plt.subplots(1, 3)
    axs[0].hist(age, bins=30, edgecolor="black")
    axs[0].set_xlabel("Age [years]", fontsize=14)
    axs[0].set_ylabel("Count [#]", fontsize=14)
    axs[0].set_title("Histogram", fontweight='bold')
    sns.kdeplot(age, ax=axs[1], fill=True)
    axs[1].set_xlabel("Age [years]", fontsize=14)
    axs[1].set_ylabel("PDF [1/years]", fontsize=14)
    axs[1].set_title("KDE Plot", fontweight='bold')
    sns.boxplot(age, ax=axs[2])
    axs[2].set_title("Box Plot", fontweight='bold', fontsize=14)
    axs[2].set_ylabel("Count [#]", fontsize=14)
    fig.suptitle("Titanic Passengers Age Distribution", fontsize=18, fontweight='bold')
    plt.show()

def plot_gender_age_distribution(male_age, female_age, total_age):
    fig, axs = plt.subplots(1, 3)
    axs[0].hist(total_age, bins=30, edgecolor="black", color='gray', label="Total")
    axs[0].hist(male_age, bins=30, edgecolor="black", color='skyblue', label="Male")
    axs[0].hist(female_age, bins=30, edgecolor="black", color='pink', label="Female")
    axs[0].set_xlabel("Age [years]", fontsize=14)
    axs[0].set_ylabel("Count [#]", fontsize=14)
    axs[0].set_title("Histogram", fontweight='bold')
    axs[0].legend(loc='upper right', title='Gender')
    sns.kdeplot(total_age, ax=axs[1], fill=True, color='gray', label='Total')
    sns.kdeplot(male_age, ax=axs[1], fill=True, color='skyblue', label='Male')
    sns.kdeplot(female_age, ax=axs[1], fill=True, color='pink', label='Female')
    axs[1].set_xlabel("Age [years]", fontsize=14)
    axs[1].set_ylabel("PDF [1/years]", fontsize=14)
    axs[1].set_title("KDE Plot", fontweight='bold')
    axs[1].legend(loc='upper right', title='Gender')
    df = [total_age, male_age, female_age]
    bp = axs[2].boxplot(df, patch_artist=True, labels=['Total', 'Male', 'Female'])
    colors = ['grey', 'skyblue', 'pink']
    for patch, color in zip(bp['boxes'], colors):
        patch.set_facecolor(color)
    axs[2].set_xlabel("Category", fontsize=14)
    axs[2].set_ylabel("Age [years]", fontsize=14)
    axs[2].set_title("Box Plot", fontweight='bold')
    fig.suptitle("Titanic Passengers Age Distribution - Gender Classified", fontsize=18, fontweight='bold')
    plt.show()

def plot_survival_rate(df):
    fig, axs = plt.subplots(nrows=2, ncols=3)
    colors = sns.color_palette('pastel')[0:2]
    axs[0][0].pie(df['male'][1].sort_index(), colors=['orange', 'blue'], startangle=90, autopct='%1.1f%%', pctdistance=1.25)
    axs[0][0].set_title('Gender - M, Pclass - 1', fontweight='bold')
    axs[0][0].legend(['Not Survived', 'Survived'], loc='lower right')
    axs[0][1].pie(df['male'][2].sort_index(), colors=['orange', 'blue'], startangle=90, autopct='%1.1f%%', pctdistance=1.25)
    axs[0][1].set_title('Gender - M, Pclass - 2', fontweight='bold')
    axs[0][1].legend(['Not Survived', 'Survived'], loc='lower right')
    axs[0][2].pie(df['male'][3].sort_index(), colors=['orange', 'blue'], startangle=90, autopct='%1.1f%%', pctdistance=1.25)
    axs[0][2].set_title('Gender - M, Pclass - 3', fontweight='bold')
    axs[0][2].legend(['Not Survived', 'Survived'], loc='lower right')
    axs[1][0].pie(df['female'][1].sort_index(), colors=['orange', 'blue'], startangle=90, autopct='%1.1f%%', pctdistance=1.25)
    axs[1][0].set_title('Gender - F, Pclass - 1', fontweight='bold')
    axs[1][0].legend(['Not Survived', 'Survived'], loc='lower right')
    axs[1][1].pie(df['female'][2].sort_index(), colors=['orange', 'blue'], startangle=90, autopct='%1.1f%%', pctdistance=1.25)
    axs[1][1].set_title('Gender - F, Pclass - 2', fontweight='bold')
    axs[1][1].legend(['Not Survived', 'Survived'], loc='lower right')
    axs[1][2].pie(df['female'][3].sort_index(), colors=['orange', 'blue'], startangle=90, autopct='%1.1f%%', pctdistance=1.25)
    axs[1][2].set_title('Gender - F, Pclass - 3', fontweight='bold')
    axs[1][2].legend(['Not Survived', 'Survived'], loc='lower right')
    fig.suptitle('Pie Chart - Survival Rates Distribution - Gender & Passenger Class Classified', fontsize=18, fontweight='bold')
    plt.show()

def plot_survival_rate_2(df):
    sex_pclass_survive = df.groupby(["Pclass", "Sex", "Survived"])
    sex_pclass_surv_vals = sex_pclass_survive.size().unstack()
    sex_pclass_surv_vals.plot(kind="bar", figsize=(10, 6))
    plt.title("Survived & Did not Survived as Function of Sex & Passenger Class", fontweight='bold', fontsize=18)
    plt.xlabel("Sex [male/female] - Passenger Class [0/1/2]", fontweight='bold')
    plt.ylabel("Passengers No. [#]", fontweight='bold')
    plt.legend(["Did not Survive", "Survived"], title="Survival Status")
    plt.show()

def plot_survival_rate_3(df):
    men_df = df[df['Sex'] == 'male']
    result = men_df.groupby('SibSp')['Survived'].value_counts(normalize=True).unstack() * 100
    print(result)
    fig, axs = plt.subplots()
    sns.heatmap(result, cmap='Blues', fmt='.1f', annot=True)
    axs.set_title("Male Survival Precentage Classified by Siblings & Spouse", fontweight='bold')
    axs.set_xlabel("Not Survived - 0, Survived - 1")
    axs.set_ylabel("No. of Siblings & Spouse [#]")
    plt.show()

def plot_survival_rate_age(df):
    df_sorted = df.sort_values('Age').dropna(subset='Age')
    steps = 2
    bins = np.arange(0, 81, steps)
    df_sorted['AgeBin'] = pd.cut(df['Age'], bins, right=True)
    age_survival = df_sorted.groupby('AgeBin')['Survived'].mean()
    bin_centers = [interval.left + (steps / 2) for interval in age_survival.index]
    fig, axs = plt.subplots()
    axs.scatter(bin_centers, age_survival * 100)
    axs.set_ylim(0, 100)
    axs.set_title("Survival Rate as Function of Age", fontweight='bold')
    axs.set_xlabel("Age [year]")
    axs.set_ylabel("Survival Rate [%]")
    plt.show()

def plot_surv_rate_embarked(df):
    df = df.dropna(subset='Embarked')
    embrk_df = df.groupby(['Embarked', 'Survived']).size().unstack()
    embrk_df.plot(kind='bar', stacked=True, color=['orange', 'blue'])
    print(embrk_df)
    plt.xlabel('Port of embarkation (C = Cherbourg, Q = Queenstown, S = Southampton)')
    plt.ylabel('Passengers No. [#]')
    plt.title('Survival Rate as Function of Port of Embarkation', fontweight='bold')
    plt.legend(title='Survival Status', labels=['Not Survived', 'Survived'])
    plt.show()

if __name__ == '__main__':
    file_name = "Titanic-Dataset.csv"
    df = pd.read_csv(file_name)
    plot_age_distribution(df["Age"])
    df = df.dropna(subset='Age')
    plot_gender_age_distribution(df[df["Sex"] == 'male']['Age'], df[df['Sex'] == 'female']['Age'], df['Age'])
    grp_df = df.groupby(['Sex', 'Pclass'])['Survived'].value_counts()
    plot_survival_rate(grp_df)
    plot_survival_rate_2(df)
    plot_survival_rate_3(df)
    plot_survival_rate_age(df)
    plot_surv_rate_embarked(df)