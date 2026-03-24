class PasswordInvalid(Exception):
    def __init__(self, message="InvalidPassword"):
        self.message = message
        super().__init__(self.message)

def pass_check(password):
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
    try:
        if special_char_flag == False:
            raise PasswordInvalid()
    except PasswordInvalid as e:
        print(f"{e}: Special char not included in the password - @ / # / & / %")
    try:
        if contain_number_flag == False:
            raise PasswordInvalid()
    except PasswordInvalid as e:
        print(f"{e}: Numbers not included in the password - 0 to 9")
    try:
        if lower_char_flag == False:
            raise PasswordInvalid()
    except PasswordInvalid as e:
        print(f"{e}: Lower char not included in the password - a to z")
    try:
        if upper_char_flag == False:
            PasswordInvalid()
    except PasswordInvalid as e:
        print(f"{e}: Upper char not included in the password - A to Z")
    try:
        if len(password) < 8:
            PasswordInvalid()
    except PasswordInvalid as e:
        print(f"{e}: Legnth of password is lower / equal to 8 chars")
    if len(password) < 8 or special_char_flag == False or contain_number_flag == False or lower_char_flag == False or upper_char_flag == False:
        return False
    return True

print(pass_check(""))
print(pass_check("Hello%"))
print(pass_check("Hello2u"))
print(pass_check("Hello2u$"))
print(pass_check("Hello2u%man"))
print(pass_check("Hello2u%"))
print(pass_check("Hell2u%"))