def read_n_lines(path, n):
    with open(path, 'r') as file:
        return [file.readline() for i in range(n)]

file_path = "/home/afik/Downloads/corona.csv"
lines_lst = read_n_lines(file_path, 4)
a = 5