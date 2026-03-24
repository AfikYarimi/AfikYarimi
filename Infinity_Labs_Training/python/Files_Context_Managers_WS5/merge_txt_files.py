import os
import glob


def merge_txt_files(files_path):
    txt_files_dirs = glob.glob(os.path.join(files_path, "*.txt"))
    txt_files_dirs.sort()
    merge_f_path = os.path.join(files_path, "merged_file.txt")
    if os.path.isfile(merge_f_path):
        os.remove(merge_f_path)
    for f_path in txt_files_dirs:
        with open(f_path, 'r') as txt_file, open(merge_f_path, 'a') as merged_file:
            merged_file.writelines(txt_file.readlines())


files_dir = "/home/afik/git/python/Files_Context_Managers_WS5/A_to_Z_Files"
merge_txt_files(files_dir)

