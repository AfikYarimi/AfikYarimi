import pandas as pd

def modifiy_sex_type(df):
    df.replace({"Sex": {"male": True, "female": False}}, inplace=True)
    # df.loc[df['Sex'] == 'male', 'Sex'] = True
    # df.loc[df['Sex'] == 'female', 'Sex'] = False
    return df

def main():
    file_name = "Titanic-Dataset.csv"
    pd.set_option('display.max_columns', None)
    pd.set_option('display.float_format', '{:.2f}'.format)
    df = pd.read_csv(file_name)
    modifiy_sex_type(df)
    a = 5

if __name__ == '__main__':
    main()