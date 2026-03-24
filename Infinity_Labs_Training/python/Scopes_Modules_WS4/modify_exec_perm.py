import os
import glob
import sys


def modify_exec_perm(directory, file_name):
    files = glob.glob(file_name, recursive=True)
    full_path = directory + "/" + files[0]
    if os.access(full_path, os.X_OK) == False:
        os.chmod(full_path, 0o776)

MY_PATH = "/home/afik/git/python/Scopes_Modules_WS4"
os.chmod(MY_PATH + "/" + sys.argv[1], 0o666)
file_name = sys.argv[1]
modify_exec_perm(MY_PATH, file_name)
