def is_global(var_name):
    return globals().get(str(var_name)) is not None

def local_var():
    b = 2
    print(is_global("b"))

a = 4
print(is_global("a"))
local_var()
print(globals())