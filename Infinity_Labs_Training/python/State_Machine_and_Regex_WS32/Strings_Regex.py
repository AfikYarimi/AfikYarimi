import re

def is_accepted_str(string):
    pattern = r'^0[01]*0$'
    return False if re.match(pattern, string) is None else True

accepted = ['00', '01110', '0101010']
non_accepted = ['0', '01', '10001', '101010', '00a0']
for string in accepted + non_accepted:
    print(is_accepted_str(string))