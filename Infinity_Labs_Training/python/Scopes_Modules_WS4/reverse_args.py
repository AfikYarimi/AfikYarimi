import sys


def reverse_args(*args):
    for arg in args[0][::-1]:
        print(arg)

reverse_args(sys.argv)