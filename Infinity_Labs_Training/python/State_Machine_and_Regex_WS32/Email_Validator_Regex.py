import re

def is_valid_email(email, pattern = re.compile(r'^\w+@\w+\.\w{1,10}$')):
    return False if re.match(pattern, email) is None else True

accepted = ['Afik@gmail.com']
not_accepted = ['Nothing', 'Afik@@gmail.com', 'Afik@.com', 'Afik@gmail.co.il', '']
for email in accepted + not_accepted:
    print(is_valid_email(email))