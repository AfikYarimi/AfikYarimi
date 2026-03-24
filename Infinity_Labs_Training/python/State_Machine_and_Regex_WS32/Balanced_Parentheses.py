import regex

pair_parentheses_pattern = regex.compile(r'^\(.*\)$')

def is_balanced_parentheses(string):
    pattern = regex.compile(r"\((?:[^()]|(?R))*\)")
    return bool(pattern.match(string))

accepted = ['(a+b)', '((a+b) * (c+d))', '(())']
not_accepted = ['((a+b)', ')(', '(()']

for my_str in accepted + not_accepted:
    print(is_balanced_parentheses(my_str))