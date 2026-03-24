import os
import pandas as pd

def csv_to_json(file_path):
    df = pd.read_csv(file_path)
    df.to_json('output.json', orient='records', lines=True)
    a = 4

path = os.getcwd()
file_name = "corona.csv"
f_path = csv_to_json(os.path.join(path, file_name))
csv_to_json(f_path)