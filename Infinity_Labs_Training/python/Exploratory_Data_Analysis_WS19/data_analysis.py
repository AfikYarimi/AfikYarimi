import pandas as pd

def var_table_creation(df):
  var_table_cols = ['Variable Name', 'Type', 'Description', 'Units', 'Values/Range/Unique Count', 'Role', 'Missing Values']
  age = ['Age', 'Numerical', '-', 'Years', f'{df['Age'].min()} to {df['Age'].max()}', 'Feature', df['Age'].isnull().sum()]
  gender = ['Gender', 'Categorical', '-', '-', 'M / F', 'Feature', df['Age'].isnull().sum()]
  city = ['City', 'Categorical', '-', '-', df['City'].nunique(), 'Feature', df['City'].isnull().sum()]
  print(df['Position'].nunique())
  position = ['Position', 'Categorical', '-', '-', df['Position'].nunique(), 'Feature', df['Position'].isnull().sum()]
  years_of_exp = ['Total years of experience', 'Numerical', '-', '-', f'{float(df['Total years of experience'].min())} to {float(df['Total years of experience'].max())}', 'Feature', 0]
  data_list = [age, gender, city, position]
  var_table_list = pd.DataFrame(data_list, columns=var_table_cols)
  return var_table_list

file_path = 'IT_Salary_Survey_EU_2020.csv'
df = pd.read_csv(file_path) # 1253 rows × 23 columns
df.drop(columns=['Timestamp']) # 24/11/2020 - 19/01/2021
df.rename(columns={'Position ': 'Position'}, inplace=True)
var_table_list = var_table_creation(df)
var_table_list
df.columns
df