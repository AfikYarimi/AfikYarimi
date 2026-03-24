def flip_num_b(num):
    float_flag = False
    num = str(num)
    result = list(num)
    for i in range(len(num)):
        result[len(num) - i - 1] = num[i]
        if num[i] == '.':
            float_flag = True
    result = ''.join(result)
    if float_flag:
        return float(result)
    return int(result)

print(flip_num_b(123))
print(flip_num_b(123.45))
print(flip_num_b("123"))
print(flip_num_b("123.45"))

