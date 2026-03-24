def NumOfChar(my_str, ch):
    count = 0
    for i in my_str:
        if i == ch:
            count += 1
    return count

print(NumOfChar("Hello lala", "l"))
print(NumOfChar("Hello Lala", "l"))

