import os.path


alphabet_lst = [chr(i) for i in range(ord('a'), ord('z') + 1)]
alphabet_dict = {}
for i in range(len(alphabet_lst)):
    alphabet_dict.update({i:alphabet_lst[i]})

def encoding(file_dir, file_name, shifts_num):
    file_path = os.path.join(file_dir, file_name)
    coded_path = os.path.join(os.path.dirname(file_path), file_name[:-4] + "_ceaser_coded.txt")
    if os.path.isfile(coded_path):
        os.remove(coded_path)
    with open(file_path, 'r') as file, open(coded_path, 'w') as coded_file:
        lines_lst = file.readlines()
        for line in lines_lst:
            for c in line[:-1]:
                if alphabet_dict.get(ord(c) - ord('a')) is None:
                    coded_file.write(c)
                else:
                    coded_file.write(alphabet_dict[(ord(c) - ord('a') + shifts_num) % 26])
            coded_file.write('\n')

def decoding(file_dir, file_name, shifts_num):
    file_path = os.path.join(file_dir, file_name[:-4] + "_ceaser_coded.txt")
    decoded_path = os.path.join(os.path.dirname(file_path), file_name[:-4] + "_ceaser_decoded.txt")
    if os.path.isfile(decoded_path):
        os.remove(decoded_path)
    with open(file_path, 'r') as file, open(decoded_path, 'w') as coded_file:
        lines_lst = file.readlines()
        for line in lines_lst:
            for c in line[:-1]:
                if alphabet_dict.get(ord(c) - ord('a')) is None:
                    coded_file.write(c)
                else:
                    coded_file.write(alphabet_dict[(ord(c) - ord('a') - shifts_num) % 26])
            coded_file.write('\n')

def ceaser_encryption():
    alphabet = [chr(i) for i in range(ord('a'), ord('z') + 1)]

f_name = "hidden_message.txt"
f_path = "/home/afik/git/python/Files_Context_Managers_WS5"
encoding(f_path, f_name, 4)
decoding(f_path, f_name, 4)

a= 5