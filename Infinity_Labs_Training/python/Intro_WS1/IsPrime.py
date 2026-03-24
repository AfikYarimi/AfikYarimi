def IsPrime(num):
    for i in range(2, int(num / 2)):
        if num % i == 0:
            return False
    return True

print(IsPrime(15))
print(IsPrime(21))
print(IsPrime(22))
print(IsPrime(29))
print(IsPrime(97))