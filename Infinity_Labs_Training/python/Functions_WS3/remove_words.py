def remove_words(words_lst, remove_words_lst):
    rm_func = lambda word: True if word not in remove_words_lst else False
    return list(filter(rm_func, words_lst))

my_words = ["a", "b", "c", "d", "e"]
rm_words = ["b", "d"]
print(my_words)
new_words_list = remove_words(my_words, rm_words)
print(new_words_list)