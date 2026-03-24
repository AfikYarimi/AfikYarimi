import pandas as pd

def get_res_table(df):
    df.dropna(subset=['Embarked'], inplace=True)
    table_1 = pd.pivot_table(df, values='Survived', index=['Pclass', 'SibSp'], columns=['Sex'], aggfunc="sum")
    table_2 = pd.pivot_table(df, values='Survived', index=['Pclass', 'SibSp'], columns=['Sex'], aggfunc="count")
    res_table = table_1 * 100 / table_2
    pd.set_option('display.float_format', '{:.2f}'.format)
    return res_table

def get_predicition(sex, pclass, res_table, sibsp=0):
    if not(sex in ['male', 'female'] and pclass in [1, 2, 3] and sibsp in [0, 1, 2, 3, 4, 5, 8]):
        raise ValueError
    if pclass == 1:
        if sex == 'male':
            return res_table.loc[(1, slice('0', '2')), 'male'].mean()
        if sex == 'female':
            return res_table.loc[(1, slice('0', '2')), 'female'].mean()
    elif pclass == 2:
        if sex == 'male':
            return res_table.loc[(2, slice('0', '2')), 'male'].mean()
        if sex == 'female':
            return res_table.loc[(2, slice('0', '2')), 'female'].mean()
    if sex == 'male':
        if sibsp > 3:
            return res_table.loc[(3, slice('4', '8')), 'male'].mean()
        else:
            return res_table.loc[(3, slice('0', '2')), 'male'].mean()
    if sex == 'female':
        if sibsp > 3:
            return res_table.loc[(3, slice('4', '8')), 'female'].mean()
        else:
            return res_table.loc[(3, slice('0', '2')), 'female'].mean()
    return None

def main():
    file_name = "Titanic-Dataset.csv"
    pd.set_option('display.max_columns', None)
    pd.set_option('display.float_format', '{:.2f}'.format)
    df = pd.read_csv(file_name)
    res_table = get_res_table(df)
    print(res_table)
    print(f"{get_predicition('female', 1,res_table, 0):.2f}%")

if __name__ == '__main__':
    main()