def FlipNum(num):
    result = 0
    while num != 0:
        result = result * 10 + num % 10
        num = int(num / 10)
    return result

print(FlipNum(1234))
print(FlipNum(9876))
