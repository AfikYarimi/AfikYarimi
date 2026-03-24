def count_each_letter(string):
    count_letter = dict()
    for c in string:
        count_letter.update({c:count_letter.pop(c, 0) + 1})
    return count_letter

count_letter_dict = count_each_letter("Hello   World")
print(count_letter_dict)
