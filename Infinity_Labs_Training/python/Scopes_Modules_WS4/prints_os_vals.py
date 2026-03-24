import sys
import os

def print_os_vals():
    print(sys.platform)
    print(os.getlogin())
    print(os.getcwd())

print_os_vals()