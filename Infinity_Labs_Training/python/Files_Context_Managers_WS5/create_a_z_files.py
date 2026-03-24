import os


def create_a_z_files():
    a_to_z = "abcdefghijklmnopqrstuvwxyz"
    cur_path = os.getcwd()
    folder_name = "A_to_Z_Files"
    files_path = os.path.join(cur_path, folder_name)
    if not os.path.isdir(files_path):
        os.mkdir(files_path)
    for c in a_to_z:
        with open(os.path.join(files_path, c + ".txt"), "a") as file:
            file.write(c)


create_a_z_files()