"""
Copy n copies of CSV Files, and Create of each JSON File.
Author: Afik Yarimi
Reviewer: Bar Leshem Oz
"""

import shutil
import os
from pathlib import Path
import pandas as pd
import time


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


def csv_to_json(source, dir):
    """
    get csv source file, and directory.
    Create json file inside this directory
    """
    file_path = Path(source)
    file_name_wo_ext = file_path.stem
    df = pd.read_csv(source)
    df.to_json(os.path.join(dir, file_name_wo_ext), orient='records', lines=True)


@measure_time
def csv_to_json_folder(dir):
    """
    Get folder path of csv files
    Create a folder and create for each csv, json file.
    """
    # file_name_wo_ext = file_path.stem
    json_folder = '_Json_Files'
    new_dir = os.path.join(dir, json_folder)
    try:
        os.mkdir(new_dir)
        print(f"Directory '{new_dir}' created successfully.")
    except FileExistsError:
        print(f"Directory '{new_dir}' already exists.")
    files_path = get_files_with_suffix(dir, '.csv')
    for file_name in files_path:
        csv_to_json(file_name, new_dir)
    return json_folder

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

@measure_time
def copy_n_files(source, n, folder_name=None):
    """
    Gets the source address of the file
    Create a folder (Default folder name: Filename_Copies), and create n copies inside this folder.
    """
    file_path = Path(source)
    dir_path = file_path.parent
    file_name_wo_ext = file_path.stem
    suffix = file_path.suffix
    copies_folder = file_name_wo_ext + '_' + str(n) +'_Copies'
    new_dir = os.path.join(dir_path, copies_folder)
    try:
        os.mkdir(new_dir)
        print(f"Directory '{new_dir}' created successfully.")
    except FileExistsError:
        print(f"Directory '{new_dir}' already exists.")
    for i in range(n):
        dest = os.path.join(new_dir, file_name_wo_ext + '_' + str(i) + suffix)
        shutil.copy(source, dest)
    return copies_folder


def main():
    path = r'/home/afik/Exercises/Resource_Management_Ex_1'
    filename = r'customers-100.csv'
    # json_folder_path = r'/home/afik/Exercises/Resource_Management_Ex_1/customers-100_5_Copies'
    n = 10000
    json_folder, copy_time = copy_n_files(os.path.join(path, filename), n)
    json_folder_path = os.path.join(path, json_folder)
    _, json_create_time = csv_to_json_folder(json_folder_path)
    print(f"Copy 10,000 of \'customers-100.csv\' takes: {copy_time:.2f} [sec]")
    print(f"Copy 10,000 of \'customers-100.csv\' takes: {json_create_time:.2f} [sec]")


if __name__ == '__main__':
    main()