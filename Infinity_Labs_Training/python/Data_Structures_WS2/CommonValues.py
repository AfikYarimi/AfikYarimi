def common_values(list1, list2):
    if len(list1) > len(list2):
        short_list = list2
        long_list = list1
    else:
        short_list = list1
        long_list = list2
    common_set = set()
    for element in short_list:
        if(element in long_list):
            common_set.add(element)
    return list(common_set)

list_1 = [1, 2, 3, 4, 5, 6, 7, 7, 'Hello']
list_2 = [3, 4, 5, 10, 'Hello', 11 , 7, 7]
print(common_values(list_1, list_2))