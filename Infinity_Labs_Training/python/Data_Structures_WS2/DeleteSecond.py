def delete_second(lst):
    for i in range(len(lst)):
        print(lst.pop((i + 1) % len(lst)))
    return "List is empty"

a = [0, 1, 2, 3, 4, 5, 6, 7, 8] # [0, 2, 4, 6]
b = [0, 1, 2, 3]

print(delete_second(a))
print(delete_second(b))

print(a)
print(b)
