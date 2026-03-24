def DivisorsSum(num):
    divisors_sum = 0
    for i in range(2, num):
        if num % i == 0:
            divisors_sum += i
    return divisors_sum

print(DivisorsSum(15))