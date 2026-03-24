import pandas as pd

def filt_data(df):
    filtered_df = df[(df['Age'] >= 15.5) & (df['Age'] <= 18) & (df['Pclass'] == 1)]
    filt_data = pd.concat([filtered_df['Name'], filtered_df['Ticket']], axis=1)
    print(filt_data)

def main():
    file_name = "Titanic-Dataset.csv"
    pd.set_option('display.max_columns', None)
    pd.set_option('display.float_format', '{:.2f}'.format)
    df = pd.read_csv(file_name)
    filt_data(df)

if __name__ == '__main__':
    main()