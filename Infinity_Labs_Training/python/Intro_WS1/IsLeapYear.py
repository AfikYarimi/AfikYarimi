def IsLeapYear(year):
    if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
        return True
    return False

print(IsLeapYear(4))
print(IsLeapYear(100))
print(IsLeapYear(400))
print(IsLeapYear(404))
print(IsLeapYear(500))