import pandas as pd

def exercise_3(df):
    for col in df.columns:
        print(col)
        print(df[col].unique())

def print_unique():
    print("Survived - [0 1]")
    print("Pclass - [3 1 2]")
    print("Sex - ['male' 'female']")
    print("SibSp - [1 0 3 4 2 5 8]")
    print("Parch - [0 1 2 5 3 4 6]")
    print("Embarked - ['S' 'C' 'Q' nan]")

def exercise_3_b(df):
    df.dropna(subset=['Embarked'], inplace=True)
    table_1 = pd.pivot_table(df, values='Survived', index=['Pclass', 'SibSp'], columns=['Sex'], aggfunc="sum")
    table_2 = pd.pivot_table(df, values='Survived', index=['Pclass', 'SibSp'], columns=['Sex'], aggfunc="count")
    res_table = table_1 * 100 / table_2
    print(table_1)
    print(table_2)
    pd.set_option('display.float_format', '{:.2f}'.format)
    print(res_table)
    a = 5

def main():
    file_name = "Titanic-Dataset.csv"
    pd.set_option('display.max_columns', None)
    df = pd.read_csv(file_name)
    # exercise_3(df)
    # print_unique()
    exercise_3_b(df)

if __name__ == '__main__':
    main()