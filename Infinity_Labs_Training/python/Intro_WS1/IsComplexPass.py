def IsComplexPass(password):
    special_char_flag = False
    contain_number_flag = False
    lower_char_flag = False
    upper_char_flag = False
    for ch in password:
        if ch in ['@', '#', '&', '%']:
            special_char_flag = True
            continue
        if ch in str(list(range(10))):
            contain_number_flag = True
            continue
        if ord(ch) in list(range(ord('a'), ord('z') + 1)):
            lower_char_flag = True
            continue
        if ord(ch) in list(range(ord('A'), ord('Z') + 1)):
            upper_char_flag = True
            continue
    if len(password) < 8 or special_char_flag == False or contain_number_flag == False or lower_char_flag == False or upper_char_flag == False:
        return False
    return True

print(IsComplexPass("Hello%"))
print(IsComplexPass("Hello2u"))
print(IsComplexPass("Hello2u$"))
print(IsComplexPass("Hello2u%man"))
print(IsComplexPass("Hello2u%"))
print(IsComplexPass("Hell2u%"))