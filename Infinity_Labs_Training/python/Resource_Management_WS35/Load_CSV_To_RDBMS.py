"""
Load all data to RDBMS (MySQL)
Author: Afik Yarimi
Reviewer: Bar Leshem Oz
"""

import os
import pandas as pd
from sqlalchemy import create_engine
from pathlib import Path
import time

file_path = r'/home/afik/Exercises/Resource_Management_Ex_1/customers-100.csv'
df = pd.read_csv(file_path)

def measure_time(func):
    """
    Decorator to measure the execution time of a function.
    """
    def wrapper(*args):
        nonlocal func
        start = time.time()
        result = func(*args)
        end = time.time()
        return result, end - start
    return wrapper


def csv_to_RDBMS(source, engine):
    """
    Get csv source file, and SQL Engine.
    Load the csv source file to the SQL Engine
    """
    file_path = Path(source)
    file_name_wo_ext = file_path.stem
    df = pd.read_csv(source)
    df.to_sql(name=file_name_wo_ext, con=engine, if_exists="replace", index=False)


def get_files_with_suffix(dir, suffix):
    """
    Get files path with a specific suffix in a given directory.
    """
    files_path = []
    try:
        for filename in os.listdir(dir):
            if filename.endswith(suffix):
                full_path = os.path.join(dir, filename)
                files_path.append(full_path)
    except FileNotFoundError:
        print(f"Error: Directory '{dir}' not found.")
    except NotADirectoryError:
        print(f"Error: '{dir}' is not a directory.")
    return files_path


def get_sql_engine(host='localhost', user='dbeaver', password='1234', database='Resource_Management'):
    return create_engine("mysql+mysqlconnector://" + user + ":" + password + "@" + host + "/" + database)

@measure_time
def load_csv_sql(dir, engine):
    """
    Gets directory and sql engine, and loads all the csv files inside the directory to the RDB.
    """
    suffix = '.csv'
    files_path = get_files_with_suffix(dir, suffix)
    for file_path in files_path:
        csv_to_RDBMS(file_path, engine)

def main():
    csv_files_dir = r'/home/afik/Exercises/Resource_Management_Ex_1/customers-100_10000_Copies'
    engine = get_sql_engine()
    n = 10000
    _, load_time = load_csv_sql(csv_files_dir, engine)
    print(f'Load all csv ({n} Copies), takes: {load_time:.2f} [sec]')

if __name__ == '__main__':
    main()